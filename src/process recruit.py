class Team:
    def __init__(self, name):
        self.name = name
        self.members = {}

    def add_member(self, member_name, task):
        self.members[member_name] = task

    def assign_tasks(self):
        print(f"Team: {self.name}")
        print("Task Assignments:")
        for member, task in self.members.items():
            print(f"- {member}: {task}")

# 팀 생성
process_team = Team("Process")

# 팀원과 역할 배정
process_team.add_member("Hailey", "Data Collection")
process_team.add_member("Judy", "Data Preprocessing")
process_team.add_member("Cow", "Data Analysis")
process_team.add_member("Josh", "Model Training & Evaluation")

# 역할 출력
process_team.assign_tasks()
