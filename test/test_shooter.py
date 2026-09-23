import unittest
from unittest.mock import AsyncMock, patch

from gdo.shooter.module_shooter import module_shooter


class User:
    def __init__(self, game_bot=False):
        self.game_bot = game_bot
        self.saved = []

    def is_system(self):
        return False

    def get_setting_value(self, key):
        self.assert_key(key)
        return self.game_bot

    def save_setting(self, key, value):
        self.assert_key(key)
        self.saved.append((key, value))

    @staticmethod
    def assert_key(key):
        if key != 'shooter_bot':
            raise AssertionError(key)


class Message:
    def __init__(self, text, user):
        self._message = text
        self._env_user = user


class ShooterTest(unittest.IsolatedAsyncioTestCase):

    def test_detects_only_strong_duckhunt_markers(self):
        self.assertEqual('duckhunt', module_shooter.detect_game('15 \\_O< 15QUACK!'))
        self.assertEqual('duckhunt', module_shooter.detect_game('The duck waddles away safely.'))
        self.assertIsNone(module_shooter.detect_game('I like ducks in general.'))

    async def test_marks_detected_game_bot_and_publishes_event(self):
        user = User()
        message = Message('\\_O< QUACK!', user)
        shooter = module_shooter()
        with patch('gdo.shooter.module_shooter.Application.EVENTS', create=True) as events:
            events.publish = AsyncMock()
            await shooter.on_new_message(message)
        self.assertEqual([('shooter_bot', '1')], user.saved)
        events.publish.assert_awaited_once_with('shooter_game_message', message, 'duckhunt')

    async def test_known_game_bot_is_not_written_again(self):
        user = User(game_bot=True)
        message = Message('The duck escapes into the sky!', user)
        shooter = module_shooter()
        with patch('gdo.shooter.module_shooter.Application.EVENTS', create=True) as events:
            events.publish = AsyncMock()
            await shooter.on_new_message(message)
        self.assertEqual([], user.saved)


if __name__ == '__main__':
    unittest.main()
