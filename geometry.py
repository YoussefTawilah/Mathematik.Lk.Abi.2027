from dataclasses import dataclass
from random import Random
from sympy import ImmutableMatrix as Vec

FREE = "Hilfsmittelfrei"
AID = "Mit Hilfsmitteln"


@dataclass(frozen=True)
class Task:
    n: Vec
    p: Vec
    k: int  # E: n dot x = k

    @property
    def parameter(self):
        return (self.k - self.n.dot(self.p)) / self.n.dot(self.n)

    @property
    def foot(self):
        return self.p + self.parameter * self.n

    @property
    def distance(self):
        return (self.p - self.foot).norm()


def generate(mode, seed):
    rng = Random(seed)
    if mode == FREE:
        entries = list(rng.choice([(1, 2, 2), (0, 3, 4)]))
    elif mode == AID:
        entries = list(rng.choice([(1, 2, 3), (2, 1, 1), (3, 2, 2)]))
    else:
        raise ValueError(mode)
    rng.shuffle(entries)
    n = Vec([v * rng.choice([-1, 1]) for v in entries])
    anchor = Vec([rng.randint(-4, 4) for _ in range(3)])
    p = anchor + rng.choice([-2, -1, 1, 2]) * n
    if mode == AID:
        p += Vec([1, 0, 0])
    return Task(n, p, n.dot(anchor))
