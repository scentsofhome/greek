import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

import game


def test_check_answer():
    assert game.check_answer(' Αθήνα ', 'αθήνα')
    assert not game.check_answer('Θεσσαλονίκη', 'Αθήνα')


def test_recognition_options_contains_correct_answer():
    scene = game.SCENES[0]
    word = scene.words[0]
    options = game.recognition_options(word, scene)
    assert word.english in options
    assert 1 <= len(options) <= 4
