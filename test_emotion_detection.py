"""Tests unitaires pour la fonction emotion_detector."""

import unittest
from EmotionDetection.emotion_detection import emotion_detector


class TestEmotionDetection(unittest.TestCase):
    """Classe de tests unitaires pour emotion_detector."""

    def test_emotion_detector_joy(self):
        """Vérifie que la joie est détectée correctement."""
        result = emotion_detector("Je suis content que cela soit arrivé")
        self.assertEqual(result['dominant_emotion'], 'joy')

    def test_emotion_detector_anger(self):
        """Vérifie que la colère est détectée correctement."""
        result = emotion_detector("Je suis vraiment en colère à ce sujet")
        self.assertEqual(result['dominant_emotion'], 'anger')

    def test_emotion_detector_disgust(self):
        """Vérifie que le dégoût est détecté correctement."""
        result = emotion_detector(
            "Je me sens dégoûté rien qu'en entendant parler de cela"
        )
        self.assertEqual(result['dominant_emotion'], 'disgust')

    def test_emotion_detector_sadness(self):
        """Vérifie que la tristesse est détectée correctement."""
        result = emotion_detector("Je suis tellement triste à ce sujet")
        self.assertEqual(result['dominant_emotion'], 'sadness')

    def test_emotion_detector_fear(self):
        """Vérifie que la peur est détectée correctement."""
        result = emotion_detector("J'ai vraiment peur que cela se produise")
        self.assertEqual(result['dominant_emotion'], 'fear')


if __name__ == "__main__":
    unittest.main()