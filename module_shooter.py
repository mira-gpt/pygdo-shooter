from gdo.base.Application import Application
from gdo.base.GDO_Module import GDO_Module
from gdo.base.GDT import GDT
from gdo.base.Message import Message
from gdo.core.GDT_Bool import GDT_Bool


class module_shooter(GDO_Module):
    """Identify game bots and expose their game messages as an internal event."""

    DUCKHUNT_MARKERS = (
        '\\_O<',
        'QUACK!',
        'duck escapes',
        'duck flies away',
        'duck waddles away',
        'duck darts away',
        'duck is gone',
    )

    def gdo_dependencies(self) -> list:
        return ['user']

    def gdo_user_config(self) -> list[GDT]:
        # This flag is assigned by the detector, not editable by the user.
        return [GDT_Bool('shooter_bot').not_null().initial('0')]

    def gdo_subscribe_events(self):
        Application.EVENTS.subscribe('new_message', self.on_new_message)

    @classmethod
    def detect_game(cls, text: str) -> str | None:
        lowered = text.lower()
        return 'duckhunt' if any(marker.lower() in lowered for marker in cls.DUCKHUNT_MARKERS) else None

    async def on_new_message(self, message: Message):
        user = message._env_user
        if user is None or user.is_system():
            return
        game = self.detect_game(message._message)
        if game is None:
            return
        if not user.get_setting_value('shooter_bot'):
            user.save_setting('shooter_bot', '1')
        await Application.EVENTS.publish('shooter_game_message', message, game)
