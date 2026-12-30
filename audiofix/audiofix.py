import logging

EXT_NAME = "Bluetooth Audio Fix"
EXT_VERSION = "1.0.0"
EXT_DESCRIPTION = "Prevents Discord from enabling handsfree mode while in a call"
EXT_SOURCE = "https://github.com/berrrrrk/test"

logger = logging.getLogger(__name__)


class Extension:
    def __init__(self, app):
        self.app = app
        self._patched = False

    def on_main_start(self):
        """Discord başladığında ses modülünü yamalamayı dene."""
        try:
            # Endcord'un ses modülüne erişim noktası varsa burada kullanılır.
            # setCommunicationModeOn metodunu boş fonksiyonla değiştirir.
            audio_manager = getattr(self.app, "audio_manager", None)
            if audio_manager is not None and hasattr(audio_manager, "setCommunicationModeOn"):
                self._original = audio_manager.setCommunicationModeOn
                audio_manager.setCommunicationModeOn = lambda *args, **kwargs: None
                self._patched = True
                logger.info("Bluetooth Audio Fix: setCommunicationModeOn patched")
            else:
                logger.warning("Bluetooth Audio Fix: audio_manager veya setCommunicationModeOn bulunamadı")
        except Exception as e:
            logger.error(f"Bluetooth Audio Fix patch error: {e}")

    def unload(self):
        """Eklenti kaldırıldığında yamayı geri al."""
        if self._patched:
            try:
                audio_manager = getattr(self.app, "audio_manager", None)
                if audio_manager is not None and hasattr(self, "_original"):
                    audio_manager.setCommunicationModeOn = self._original
                    logger.info("Bluetooth Audio Fix: patch reverted")
            except Exception as e:
                logger.error(f"Bluetooth Audio Fix unload error: {e}")
        logger.info("Bluetooth Audio Fix unloaded")
