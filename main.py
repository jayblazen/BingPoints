import pyautogui
import requests
import random
import time


def start():
    open_edge()
    open_searchbar()
    type_random_word()


def get_list_of_words():
    response = requests.get(
        'https://www.mit.edu/~ecprice/wordlist.10000',
        timeout=10
    )
    string_of_words = response.content.decode('utf-8')
    list_of_words = string_of_words.splitlines()

    return list_of_words


def open_edge():
    pyautogui.moveTo(1012, 1060, duration=0.2)
    pyautogui.click(1012, 1060)


def open_searchbar():
    pyautogui.moveTo(1012, 61, duration=0.2)
    pyautogui.click(1012, 61)


def type_random_word():
    words = get_list_of_words()
    loop_amt = range(3)
    for i in loop_amt:
        random_word = random.choice(words)
        pyautogui.write(random_word)
        pyautogui.press('enter')
        time.sleep(5)


start()
