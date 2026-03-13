class Data:
  planSteps: PlanStep[int]

  def __init__(self, planSteps):
    self.planSteps = planSteps

class PlanStep:
  title: str
  contest: Contest
  attachments: Attachments
  def __init__(self, title, contest, attachments):
    self.title = title
    self.contest = contest
    self.attachments = attachments

class Contest:
  title: str
  link: str
  problems: Problem[int]

  def __init__(self, title, link, problems):
    self.title = title
    self.link = link
    self.problems = problems

class Problem:
  name: str
  title: str
  link: str
  isOptimization: bool
  solvingStatus: ProblemStatus
  upsolvingStatus: ProblemStatus

  def __init__(self, name, title, link, isOptimization, solvingStatus, upsolvingStatus):
    self.name = name
    self.title = title
    self.link = link
    self.isOptimization = isOptimization
    self.solvingStatus = solvingStatus
    self.upsolvingStatus = upsolvingStatus

class ProblemStatus:
  points: float
  submissions: int

  def __init__(self, points, submissions):
    self.points = points
    self.submissions = submissions

class Attachment:
  id: str
  name: str

  def __init__(self, id, name):
    self.id = id
    self.name = name

class Attachments:
  id: str

  def __init__(self, id):
    self.id = id