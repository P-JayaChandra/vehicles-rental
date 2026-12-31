"""Review moderation and rating aggregation."""
from dataclasses import dataclass
from statistics import mean

@dataclass(frozen=True)
class Review:
    customer_id: int
    vehicle_id: int
    rating: int
    comment: str
    approved: bool=False

    def __post_init__(self):
        if not 1 <= self.rating <= 5: raise ValueError("Rating must be between 1 and 5")
        if len(self.comment)>2000: raise ValueError("Review is too long")

def average_rating(reviews,approved_only=True):
    selected=[r.rating for r in reviews if r.approved or not approved_only]
    return round(mean(selected),2) if selected else None
