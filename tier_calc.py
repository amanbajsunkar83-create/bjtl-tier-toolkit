from dataclasses import dataclass

WEIGHTS = {
    "uhc": 1.0,
    "netherop": 1.15,
    "gap": 0.95,
}

TIER_SCORE = {
    "HT1": 100, "LT1": 90,
    "HT2": 80,  "LT2": 70,
    "HT3": 60,  "LT3": 50,
    "HT4": 40,  "LT4": 30,
    "HT5": 20,  "LT5": 10,
}

@dataclass
class PlayerResult:
    name: str
    kits: dict[str, str]

    def overall_score(self) -> float:
        total = 0.0
        w_sum = 0.0
        for kit, tier in self.kits.items():
            w = WEIGHTS.get(kit.lower(), 1.0)
            s = TIER_SCORE.get(tier.upper(), 0)
            total += s * w
            w_sum += w
        return round(total / w_sum, 2) if w_sum else 0.0

if __name__ == "__main__":
    sample = PlayerResult("SamplePlayer", {"uhc": "LT2", "netherop": "HT3", "gap": "LT2"})
    print(sample.name, sample.overall_score())
