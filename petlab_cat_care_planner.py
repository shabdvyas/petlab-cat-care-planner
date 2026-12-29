"""Cat Care Planner - daily routines for indoor and outdoor cats."""
from dataclasses import dataclass

@dataclass
class Cat:
    name: str
    weight_kg: float
    age_years: float
    indoor: bool = True
    wet_food_pct: float = 50.0

    @property
    def stage(self):
        return "kitten" if self.age_years < 1 else "senior" if self.age_years >= 11 else "adult"

def water_target(cat):
    low, high = 40 * cat.weight_kg, 60 * cat.weight_kg
    # Wet food is ~78% water; assume 200g food/day scaled by weight
    food_g = 55 * cat.weight_kg
    from_food = food_g * (cat.wet_food_pct/100) * 0.78 + food_g * (1-cat.wet_food_pct/100) * 0.10
    bowl = max(0, (low+high)/2 - from_food)
    return low, high, from_food, bowl

def play_minutes(cat):
    base = {"kitten": 60, "adult": 30, "senior": 20}[cat.stage]
    return base + (15 if cat.indoor else 0)

def calories(cat):
    rer = 70 * (cat.weight_kg ** 0.75)
    factor = {"kitten": 2.5, "adult": 1.2 if cat.indoor else 1.6, "senior": 1.1}[cat.stage]
    return rer * factor

def litter_plan(num_cats):
    return {"boxes": num_cats + 1, "scoop": "twice daily", "full_change": "weekly",
            "rule": "one box per cat plus one extra, on different floors if possible"}

def daily_schedule(cat):
    play = play_minutes(cat)
    sessions = max(2, play // 15)
    return [("07:00", "Fresh water + breakfast (half ration)"),
            ("07:15", f"Play session 1 ({play//sessions} min wand toy)"),
            ("12:00", "Litter scoop, check water level"),
            ("18:00", f"Play session 2 ({play//sessions} min) + puzzle feeder"),
            ("19:00", "Dinner (half ration)"),
            ("21:00", "Grooming / brush, litter scoop, lights-down wind-down")]

def enrichment_ideas(cat):
    ideas = ["Cardboard box rotation", "Window perch bird-watching", "Catnip/silvervine toy",
             "Scratching post near sleeping spot", "Treat scatter hunt"]
    if cat.stage == "kitten": ideas.append("Short frequent play, no laser-only sessions")
    if cat.stage == "senior": ideas.append("Low step to favourite spots, warm bed")
    return ideas

def report(cat, num_cats=1):
    low, high, from_food, bowl = water_target(cat)
    print(f"=== {cat.name} ({cat.stage}, {cat.weight_kg} kg, {'indoor' if cat.indoor else 'outdoor'}) ===")
    print(f"Calories: {calories(cat):.0f} kcal/day | Play: {play_minutes(cat)} min/day")
    print(f"Water: {low:.0f}-{high:.0f} ml/day, ~{from_food:.0f} ml from food, offer ~{bowl:.0f} ml in bowl/fountain")
    print("Litter:", litter_plan(num_cats))
    for time, task in daily_schedule(cat):
        print(f"  {time}  {task}")
    print("Enrichment:", "; ".join(enrichment_ideas(cat)))
    print()

if __name__ == "__main__":
    report(Cat("Whiskers", 4.2, 3, True, 50), num_cats=2)
    report(Cat("Simba", 5.0, 0.6, True, 70), num_cats=2)
    report(Cat("Old Tom", 3.8, 13, False, 30), num_cats=1)

# --- Extra: scratching, hiding, and vet cadence ---
def scratcher_recommendation(cat):
    if cat.age_years>=11: return "Horizontal cardboard scratcher (gentle on joints)"
    if cat.weight_kg>5: return "Tall sturdy sisal post, 80cm+, weighted base"
    return "Sisal post + cardboard pad near sleeping area"

def hiding_spots_needed(num_cats):
    return num_cats+1

def vet_visit_cadence(cat):
    if cat.stage=="kitten": return "Every 3-4 weeks until 16 weeks, then annual"
    if cat.stage=="senior": return "Every 6 months with blood work"
    return "Annual wellness exam + dental check"

def hairball_risk(cat, long_hair=False):
    risk=2+(3 if long_hair else 0)+(1 if cat.indoor else 0)
    return "high - brush daily, hairball paste weekly" if risk>=5 else "low - brush weekly"

if __name__=="__main__":
    demo=Cat("Whiskers",4.2,3,True,50)
    print("Scratcher:", scratcher_recommendation(demo))
    print("Hiding spots for 2 cats:", hiding_spots_needed(2))
    print("Vet cadence:", vet_visit_cadence(demo), "| Hairball:", hairball_risk(demo,True))
