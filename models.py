class P4Student:
    """Student grade and attendance model for YTU P4."""

    WEIGHTS = {
        "quiz_1": 0.10,
        "quiz_2": 0.10,
        "midterm": 0.15,
        "end_of_term": 0.30,
        "writing_portfolio": 0.15,
        "speaking_circle": 0.05,
        "speaking_exam": 0.10,
        "cpg": 0.05,
    }

    MAX_ABSENCE = 30
    PASS_SCORE = 60.0

    def __init__(
        self,
        name="Student",
        quiz_1=None,
        quiz_2=None,
        midterm=None,
        end_of_term=None,
        writing_portfolio=None,
        speaking_circle=None,
        speaking_exam=None,
        cpg=None,
        absence_used=0,
    ):
        self.name = name
        self.quiz_1 = quiz_1
        self.quiz_2 = quiz_2
        self.midterm = midterm
        self.end_of_term = end_of_term
        self.writing_portfolio = writing_portfolio
        self.speaking_circle = speaking_circle
        self.speaking_exam = speaking_exam
        self.cpg = cpg
        self.absence_used = absence_used

    def __str__(self):
        entered = 0
        for key in self.WEIGHTS:
            if getattr(self, key) is not None:
                entered += 1
        return (
            f"{self.name} | Exams entered: "
            f"{entered}/{len(self.WEIGHTS)} | "
            f"Absence: {self.absence_used}/{self.MAX_ABSENCE}"
        )
