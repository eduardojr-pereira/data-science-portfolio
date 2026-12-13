"""Bilingual command-line adapter for the shared Python game rules."""
from __future__ import annotations

import argparse
from getpass import getpass
from pathlib import Path
import random

from engine import Game, MAX_ERRORS, Outcome, spelling
from strategies import Guesser, Strategy
from vocabulary import DrawSession, LEVELS, Vocabulary

DRAWINGS = (r"""
 +---+
 |   |
     |
     |
     |
     |
=========""", r"""
 +---+
 |   |
 O   |
     |
     |
     |
=========""", r"""
 +---+
 |   |
 O   |
 |   |
     |
     |
=========""", r"""
 +---+
 |   |
 O   |
/|   |
     |
     |
=========""", r"""
 +---+
 |   |
 O   |
/|\  |
     |
     |
=========""", r"""
 +---+
 |   |
 O   |
/|\  |
/    |
     |
=========""", r"""
 +---+
 |   |
 O   |
/|\  |
/ \  |
     |
=========""")

MESSAGES = {
    'en': {
        'title': 'HANGMAN', 'mode': 'Mode [1] Solo [2] Two players [3] Computer [q] Quit: ',
        'level': 'Difficulty [1] Easy [2] Medium [3] Hard: ',
        'strategy': 'Algorithm [1] Random [2] Frequency [3] Adaptive [4] Entropy: ',
        'secret': 'Enter secret word (hidden): ', 'guess': 'Your letter: ',
        'computer': 'Computer guesses: ', 'word': 'Word', 'errors': 'Errors',
        'won': 'Word solved!', 'lost': 'No attempts remaining.', 'answer': 'Answer',
        'again': 'Play again? [y/N]: ', 'yes': ('y', 'yes'), 'invalid_choice': 'Choose one of the options.',
        'invalid_word': 'Use 3–20 letters; no spaces, digits or punctuation.',
        'hit': 'Correct!', 'miss': 'Not in the word.', 'repeated': 'Already tried.',
        'invalid': 'Enter exactly one letter.', 'finished': 'Round finished.',
        'data_required': 'Provide --vocabulary-dir to use this mode.',
        'data_error': 'Could not load the selected vocabulary.', 'pool_exhausted': 'No unused words remain in this level.'
    },
    'pt-BR': {
        'title': 'JOGO DA FORCA', 'mode': 'Modo [1] Individual [2] Dois jogadores [3] Computador [q] Sair: ',
        'level': 'Dificuldade [1] Fácil [2] Médio [3] Difícil: ',
        'strategy': 'Algoritmo [1] Aleatório [2] Frequência [3] Adaptativo [4] Entropia: ',
        'secret': 'Digite a palavra secreta (oculta): ', 'guess': 'Sua letra: ',
        'computer': 'Computador tenta: ', 'word': 'Palavra', 'errors': 'Erros',
        'won': 'Palavra descoberta!', 'lost': 'Tentativas esgotadas.', 'answer': 'Resposta',
        'again': 'Jogar novamente? [s/N]: ', 'yes': ('s', 'sim'), 'invalid_choice': 'Escolha uma das opções.',
        'invalid_word': 'Use 3–20 letras; sem espaços, números ou pontuação.',
        'hit': 'Acertou!', 'miss': 'Não há essa letra.', 'repeated': 'Essa letra já foi utilizada.',
        'invalid': 'Digite uma única letra.', 'finished': 'A partida já terminou.',
        'data_required': 'Informe --vocabulary-dir para utilizar este modo.',
        'data_error': 'Não foi possível carregar o vocabulário selecionado.', 'pool_exhausted': 'Não restam palavras inéditas neste nível.'
    }
}


def run_game(language='pt-BR', vocabulary_dir=None, seed=None, input_fn=input,
             secret_fn=getpass, output=print):
    m = MESSAGES[language]
    rng = random.Random(seed)
    session = DrawSession(rng)
    vocabulary = None
    guesser = None

    def choose(prompt, options):
        while True:
            result = input_fn(m[prompt]).strip().lower()
            if result in options:
                return result
            output(m['invalid_choice'])

    def secret():
        while True:
            try:
                return spelling(secret_fn(m['secret']))
            except ValueError:
                output(m['invalid_word'])

    def render(game):
        output(DRAWINGS[len(game.incorrect)])
        output(f"{m['word']}: {game.masked}")
        output(f"{m['errors']}: {', '.join(game.incorrect)} ({len(game.incorrect)}/{MAX_ERRORS})")

    output(m['title'])
    while True:
        mode = choose('mode', ('1', '2', '3', 'q'))
        if mode == 'q':
            return
        if mode in ('1', '3') and vocabulary is None:
            if vocabulary_dir is None:
                output(m['data_required']); continue
            try:
                vocabulary = Vocabulary.load(Path(vocabulary_dir), language)
            except (OSError, ValueError, KeyError, TypeError):
                output(m['data_error']); continue
        strategy = None
        if mode == '1':
            level = LEVELS[int(choose('level', ('1', '2', '3'))) - 1]
            try:
                word = session.choose(vocabulary, level)
            except LookupError:
                output(m['pool_exhausted']); continue
        else:
            if mode == '3':
                strategy = tuple(Strategy)[int(choose('strategy', ('1', '2', '3', '4'))) - 1]
                if guesser is None:
                    guesser = Guesser(vocabulary.reference(), rng)
            word = secret()
        game = Game(word)
        while not game.finished:
            render(game)
            if strategy is None:
                guess = input_fn(m['guess'])
            else:
                guess = guesser.choose(strategy, game.public)
                output(m['computer'] + guess)
            outcome = game.guess(guess)
            output(m[outcome.value])
        render(game)
        output(f"{m['won'] if game.won else m['lost']} {m['answer']}: {game.answer}")
        if input_fn(m['again']).strip().lower() not in m['yes']:
            return


def main():
    parser = argparse.ArgumentParser(description='Hangman — NLP & Probability')
    parser.add_argument('--language', choices=tuple(MESSAGES), default='pt-BR')
    parser.add_argument('--vocabulary-dir', type=Path, help='Directory containing canonical vocabulary JSON files')
    parser.add_argument('--seed', type=int, help='Optional reproducible random sequence')
    args = parser.parse_args()
    try:
        run_game(args.language, args.vocabulary_dir, args.seed)
    except (EOFError, KeyboardInterrupt):
        return


if __name__ == '__main__':
    main()
