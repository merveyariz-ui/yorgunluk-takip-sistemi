import numpy as np
import pygame
import config

class AlarmSistemi:
    def __init__(self):
        pygame.mixer.init()
        self.ses = self._ses_olustur(config.ALARM_FREKANS, config.ALARM_SURE)

    def _ses_olustur(self, frekans, sure):
        sample_rate, _, channels = pygame.mixer.get_init()
        t = np.linspace(0, sure, int(sample_rate * sure), False)
        dalga = np.sin(frekans * t * 2 * np.pi)
        ses_verisi = (dalga * 32767 * 0.5).astype(np.int16)
        if channels == 2:
            ses_verisi = np.column_stack((ses_verisi, ses_verisi))
        return pygame.sndarray.make_sound(ses_verisi)

    def cal(self):
        if not pygame.mixer.get_busy():
            self.ses.play()

    def kapat(self):
        pygame.mixer.quit()