import random
import time
from io import TextIOWrapper
from pathlib import Path
from typing import Literal

SENTENCE_FILE = Path('sentences.txt')
PREMADE_SENTENCES = [
    'the quick brown fox jumps over the lazy dog',
    'the five boxing wizards jump quickly',
    'sphinx of black quartz judge my vow',
    'pack my box with five dozen liquor jugs',
    'how vexingly quick daft zebras jump',
    'jackdaws love my big sphinx of quartz',
    'a quick movement of the enemy will jeopardize six gunboats',
    'amazingly few discotheques provide jukeboxes',
    'we promptly judged antique ivory buckles for the next prize',
    'my girl wove six dozen plaid jackets before she quit',
]


def ask_question(question: str, confirm: bool) -> str:
    while True:
        answer = input(f'{question}: ').lower().strip()
        if not answer:
            print('Must not be empty')
            continue
        if confirm:
            answer_confirmed = confirm_answer(answer)
            if not answer_confirmed:
                continue
        return answer


def ask_question_with_answers(question: str, answers: list, confirm: bool) -> str:
    while True:
        answer = ask_question(question, confirm)
        if answer not in answers:
            print('Not a valid option')
            continue
        return answer


def ask_yes_no(question: str) -> bool:
    answer = ask_question_with_answers(f'{question} (y/n)', ['y', 'n'], False)
    return answer == 'y'


def confirm_answer(answer: str) -> bool:
    confirmation = ask_yes_no(f'Is {answer} correct?')
    return confirmation


def open_sentence_file(mode: Literal['r', 'w', 'a', 'r+', 'w+', 'a+']) -> TextIOWrapper:
    return open(SENTENCE_FILE, mode, encoding='utf-8')


def read_sentence_file() -> list:
    with open_sentence_file('r') as f:
        sentences = f.read()
    return sentences.splitlines()


def fill_sentence_file() -> None:
    with open_sentence_file('w') as f:
        for sentence in PREMADE_SENTENCES:
            f.write(f'{sentence}\n')


def clear_empty_rows() -> None:
    with open_sentence_file('r+') as f:
        sentences = f.read()
        f.seek(0)
        for sentence in sentences.splitlines():
            if sentence.strip():
                f.write(f'{sentence.strip()}\n')
        f.truncate()


def load_sentences() -> None:
    try:
        existing_sentences = read_sentence_file()
        print('Using existing sentence file')
        if existing_sentences:
            print('Using existing sentences')
            clear_empty_rows()
        else:
            print('Filling in premade sentences')
            fill_sentence_file()
    except FileNotFoundError:
        print('Creating sentence file')
        fill_sentence_file()


def check_file_full() -> bool:
    sentences = read_sentence_file()
    if not sentences:
        print('File is empty')
    return bool(sentences)


def print_sentences() -> int:
    sentences = read_sentence_file()
    print('\nYour current sentences are:')
    for number, sentence in enumerate(sentences, 1):
        print(f'{number}. {sentence}')
    return len(sentences)


def list_sentences() -> None:
    if not check_file_full():
        return
    print_sentences()
    input('\nPress enter when done: ')


def add_sentence() -> None:
    added_sentence = ask_question('\nWrite the sentence you want to add', True)
    with open_sentence_file('a+') as f:
        f.seek(0)
        sentences = f.read()
        if added_sentence not in sentences.splitlines():
            f.write(f'{added_sentence}\n')
            print(f'Added "{added_sentence}"')
            return
    print(f'"{added_sentence}" already exists')


def remove_sentence() -> None:
    if not check_file_full():
        return
    sentences = read_sentence_file()
    sentence_amount = print_sentences()
    chosen_sentence = int(ask_question_with_answers(f'Choose a sentence to remove (1-{sentence_amount})', list(map(str, range(1, sentence_amount + 1))), True))
    removed_sentence = sentences.pop(chosen_sentence - 1)
    with open_sentence_file('w') as f:
        for sentence in sentences:
            f.write(f'{sentence}\n')
    print(f'Removed "{removed_sentence}"')


def reset_file() -> None:
    has_confirmed = ask_yes_no('Are you sure you would like to reset the file (will only contain premade sentences)?')
    if has_confirmed:
        fill_sentence_file()
        print('File reset')


def start_countdown():
    countdown_length = 5
    print('Get ready!')
    while 0 < countdown_length:
        print(f'{countdown_length}')
        countdown_length -= 1
        time.sleep(1)


def present_sentence(sentence: str):
    written_sentence = ask_question(f'{sentence}', False)
    return written_sentence
    

def choose_round_amount(sentence_amount: int) -> int:
    while True:
        try:
            max_rounds = int(ask_question('What is the maximum amount of rounds you are willing to play?', True))
            if max_rounds < 1:
                print('Must be greater than 0')
                continue
            break
        except ValueError:
            print('Must be a whole number')
    if max_rounds > sentence_amount:
        round_amount = sentence_amount
    else:
        round_amount = max_rounds
    print(f'Total rounds: {round_amount}')
    return round_amount


def play_rounds(sentences: list):
    round_amount = choose_round_amount(len(sentences))
    chosen_sentences = random.sample(sentences, round_amount)
    written_sentences = []
    start_countdown()
    start = time.perf_counter()
    for i, sentence in enumerate(chosen_sentences, 1):
        print(f'\n{i}. {'-' * 20}')
        written_sentence = present_sentence(sentence)
        written_sentences.append(written_sentence)
    end = time.perf_counter()
    return chosen_sentences, written_sentences, (end - start)


def calculate_wpm(sentences: list, total_time: float):
    total_decimals = 2
    total_chars = 0
    for sentence in sentences:
        total_chars += len(sentence)
    total_words = total_chars / 5
    total_minutes = total_time / 60
    return round(total_words / total_minutes, total_decimals)


def get_sentence_characters(sentence_list: list):
    total_chars = ''
    for sentence in sentence_list:
        total_chars += sentence
    return total_chars


def calculate_accuracy(original_sentences: list, written_sentences: list):
    total_correct = 0
    for i, char in enumerate(original_chars):
        try:
            if char in written_chars[i]:
                total_correct += 1
        except IndexError:
            break
    print(f'{total_correct} out of {len(original_chars)}')


def start_test():
    if not check_file_full():
        return
    is_ready = ask_yes_no('Are you ready to begin the test?')
    if not is_ready:
        return
    sentences = read_sentence_file()
    chosen_sentences, written_sentences, total_time = play_rounds(sentences)
    wpm = calculate_wpm(written_sentences, total_time)
    accuracy = calculate_accuracy(chosen_sentences, written_sentences)



def main() -> None:
    load_sentences()
    while True:
        menu_choice = ask_question_with_answers('\n---Typing Speed Tester---\n1. Begin test\n2. List current sentences\n3. Add a sentence\n4. Remove a sentence\n5. Reset file\n6. Quit\nChoose an option', ['1.', '2.', '3.', '4.', '5.', '6.', '1', '2', '3', '4', '5', '6'], False)
        match menu_choice:
            case '1.' | '1':
                start_test()
            case '2.' | '2':
                list_sentences()
            case '3.' | '3':
                add_sentence()
            case '4.' | '4':
                remove_sentence()
            case '5.' | '5':
                reset_file()
            case '6.' | '6':
                print('Quitting...')
                return


if __name__ == '__main__':
    main()
