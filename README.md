# pygdo-shooter

`pygdo-shooter` is a passive PyGDO game-bot detector.  It recognises strong
Duckhunt/Quackbot markers, stores the non-user-editable `shooter_bot` user
configuration on the originating account, and publishes:

```python
await Application.EVENTS.publish('shooter_game_message', message, 'duckhunt')
```

Mira or another opt-in module can subscribe to that event.  Shooter does not
post into channels by itself.

## Install

Clone into `gdo/shooter`, then register its user configuration and enable the
module:

```sh
./gdo_adm.sh install shooter
```

Restart the Dog after installation.

## Test

```sh
python3 -m unittest gdo.shooter.test.test_shooter
```
