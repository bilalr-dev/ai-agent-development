import random
import secrets
import string
from datetime import datetime


def get_current_time():
    """
    Return current date and time.
    :return:
    """
    return datetime.now().strftime("%d-%m-%Y-%I:%M:%S %p")


def roll_dice():
    """
    Return a random number from 1 to 6 inclusive.
    """
    return random.randint(1, 6)


def generate_password(length=12):
    """
    Generate a secure random password
    :param length:
    :return password:
    """
    characters = string.ascii_letters + string.digits + string.punctuation

    password = ""
    for _ in range(length):
        password += secrets.choice(characters)

    return password
