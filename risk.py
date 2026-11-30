from dataclasses import dataclass

@dataclass
class Risk:
    id: str
    description: str
    likelihood: int
    impact: int
    control: str
    owner: str
    evidence: str = ""
    status: str = "open"
    def __post_init__(self):
        if not all(isinstance(x,int) and 1<=x<=5 for x in (self.likelihood,self.impact)):
            raise ValueError("Likelihood and impact must be integers from 1 to 5")
    @property
    def score(self):
        return self.likelihood*self.impact
    @property
    def rating(self):
        return "high" if self.score>=15 else "medium" if self.score>=6 else "low"
    def close(self,evidence):
        if not evidence.strip(): raise ValueError("Closure evidence required")
        self.evidence=evidence
        self.status="closed"

def open_risks(items):
    return sorted((r for r in items if r.status=="open"),key=lambda r:(-r.score,r.id))

if __name__=="__main__":
    items=[Risk("R01","Excessive access",4,5,"PR.AA","Identity team"),Risk("R02","Missing inventory",3,3,"ID.AM","IT operations")]
    for r in open_risks(items): print(r.id,r.rating,r.score,r.owner)
