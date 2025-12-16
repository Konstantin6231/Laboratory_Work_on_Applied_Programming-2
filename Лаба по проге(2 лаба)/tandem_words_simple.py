
import re
import argparse
from typing import List, Tuple
import os


class TandemWordsFinder:

    PATTERN = r'\b([а-яa-z]{2,})\1\b'
    
    def __init__(self):
        self.regex = re.compile(self.PATTERN, re.IGNORECASE)
    
    def find_in_text(self, text: str) -> List[Tuple[str, str]]:
        if not text or not text.strip():
            return []
        
        results = []
        for match in self.regex.finditer(text):
            word = match.group(0)
            
            if len(word) % 2 != 0:
                continue
                
            half = len(word) // 2
            repeated_part = word[:half]
            
            if word[half:] == repeated_part:
                results.append((word, repeated_part))
        
        return results
    
    def find_in_file(self, file_path: str) -> List[Tuple[str, str]]:

        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                content = file.read()
            return self.find_in_text(content)
        except FileNotFoundError:
            print(f"Ошибка: Файл '{file_path}' не найден")
            return []
        except Exception as e:
            print(f"Ошибка при чтении файла: {e}")
            return []
    
    def analyze_word(self, word: str) -> bool:
        if not word or len(word) < 4:
            return False
        
        if len(word) % 2 != 0:
            return False
        
        half = len(word) // 2
        first_half = word[:half]
        second_half = word[half:]
        
        return first_half == second_half


def display_results(results: List[Tuple[str, str]]):
    if not results:
        print("Тандемные слова не найдены")
        return
    
    print(f"\nНайдено {len(results)} тандемных слов:")
    print("-" * 40)
    
    for i, (word, part) in enumerate(results, 1):
        print(f"{i}. '{word}' - повторяется '{part}'")


def interactive_mode():
    print("Программа поиска тандемных слов")
    
    finder = TandemWordsFinder()
    
    while True:
        print("\nМеню:")
        print("1. Анализировать текст")
        print("2. Проверить слово")
        print("3. Анализировать файл")
        print("4. Выход")
        
        choice = input("\nВыбор: ").strip()
        
        if choice == '1':
            analyze_text_interactive(finder)
        elif choice == '2':
            check_word_interactive(finder)
        elif choice == '3':
            analyze_file_interactive(finder)
        elif choice == '4':
            print("Выход")
            break
        else:
            print("Неверный выбор")


def analyze_text_interactive(finder: TandemWordsFinder):
    print("\nВведите текст (пустая строка для завершения):")
    
    lines = []
    while True:
        try:
            line = input()
            if line == "":
                break
            lines.append(line)
        except EOFError:
            break
    
    if not lines:
        print("Текст не введен")
        return
    
    text = "\n".join(lines)
    results = finder.find_in_text(text)
    display_results(results)


def check_word_interactive(finder: TandemWordsFinder):
    word = input("\nВведите слово: ").strip()
    
    if not word:
        print("Слово не введено")
        return
    
    if finder.analyze_word(word):
        print(f"Слово '{word}' является тандемным")
    else:
        print(f"Слово '{word}' не является тандемным")


def analyze_file_interactive(finder: TandemWordsFinder):
    filename = input("\nВведите имя файла: ").strip()
    
    if not filename:
        print("Имя файла не введено")
        return
    
    results = finder.find_in_file(filename)
    display_results(results)


def main():
    parser = argparse.ArgumentParser(
        description='Поиск тандемных слов'
    )
    
    parser.add_argument(
        '--text',
        help='Текст для анализа'
    )
    
    parser.add_argument(
        '--file',
        help='Путь к файлу для анализа'
    )
    
    args = parser.parse_args()
    
    finder = TandemWordsFinder()
    
    if args.text:
        results = finder.find_in_text(args.text)
        display_results(results)
    elif args.file:
        results = finder.find_in_file(args.file)
        display_results(results)
    else:
        interactive_mode()


if __name__ == "__main__":
    main()