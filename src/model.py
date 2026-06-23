from __future__ import annotations

import re


class SentimentModel:
    def __init__(self) -> None:
        self.positive_words = {
            "excellent",
            "super",
            "genial",
            "génial",
            "parfait",
            "incroyable",
            "satisfait",
            "rapide",
            "recommande",
            "merci",
            "aime",
        }
        self.negative_words = {
            "mauvais",
            "nul",
            "horrible",
            "lent",
            "decu",
            "déçu",
            "probleme",
            "problème",
            "bug",
            "cher",
            "deteste",
            "déteste",
        }

    def predict(self, text: str) -> dict[str, float | str]:
        tokens = self._tokenize(text)
        if not tokens:
            return {"label": "NEUTRE", "score": 0.5}

        positive_count = sum(token in self.positive_words for token in tokens)
        negative_count = sum(token in self.negative_words for token in tokens)

        if positive_count > negative_count:
            score = self._confidence(positive_count, tokens)
            return {"label": "POSITIF", "score": score}
        if negative_count > positive_count:
            score = self._confidence(negative_count, tokens)
            return {"label": "NEGATIF", "score": score}
        return {"label": "NEUTRE", "score": 0.5}

    @staticmethod
    def _tokenize(text: str) -> list[str]:
        return re.findall(r"[a-zA-ZÀ-ÿ']+", text.lower())

    @staticmethod
    def _confidence(matches: int, tokens: list[str]) -> float:
        score = 0.55 + min(matches / max(len(tokens), 1), 1.0) * 0.45
        return round(score, 2)
