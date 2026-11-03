"""Tests for the hello module."""

import subprocess
import sys

import pytest

from hello import greet


class TestGreetHappyPath:
    def test_returns_expected_greeting(self):
        assert greet("World") == "Hello, World!"

    def test_uses_provided_name(self):
        assert greet("Claude") == "Hello, Claude!"


class TestGreetEdgeCases:
    def test_empty_string(self):
        assert greet("") == "Hello, !"

    def test_whitespace_name(self):
        assert greet("   ") == "Hello,    !"

    def test_name_with_punctuation(self):
        assert greet("O'Brien") == "Hello, O'Brien!"

    def test_unicode_name(self):
        assert greet("José") == "Hello, José!"

    def test_emoji_name(self):
        assert greet("👋") == "Hello, 👋!"

    def test_long_name(self):
        name = "a" * 1000
        assert greet(name) == f"Hello, {name}!"


class TestGreetReturnType:
    def test_returns_str(self):
        assert isinstance(greet("World"), str)


class TestMainEntryPoint:
    def test_script_prints_default_greeting(self):
        result = subprocess.run(
            [sys.executable, "hello.py"],
            capture_output=True,
            text=True,
            check=True,
        )
        assert result.stdout.strip() == "Hello, World!"
