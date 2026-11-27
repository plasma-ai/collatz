"""Shared check protocol and owner-relative inputs."""
from pathlib import Path
from tools import Checker

CHECK=Checker(quiet=True)
BASE=Path(__file__).resolve().parents[1]
ASSETS=BASE/'assets'
OUTPUT=BASE/'output'

def need(value,message):
    if not CHECK.check(message,bool(value)):
        raise ArithmeticError(message)

def prepare_output():
    OUTPUT.mkdir(exist_ok=True)
