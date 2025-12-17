# ========================================
# 1. SINGLE INHERITANCE
# ========================================
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def introduce(self):
        return f"Hi, I'm {self.name}, age {self.age}"

class Student(Person):
    def __init__(self, name, age, student_id):
        super().__init__(name, age)
        self.student_id = student_id
    
    def study(self):
        return f"{self.name} is studying hard!"

# ========================================
# 2. MULTIPLE INHERITANCE
# ========================================
class Academic:
    def __init__(self, grade_level):
        self.grade_level = grade_level
    
    def get_academic_info(self):
        return f"Grade Level: {self.grade_level}"

class Athlete:
    def __init__(self, sport):
        self.sport = sport
    
    def get_sport_info(self):
        return f"Plays: {self.sport}"

class StudentAthlete(Academic, Athlete):
    def __init__(self, name, grade_level, sport):
        super().__init__(grade_level)
        Athlete.__init__(self, sport)
        self.name = name
    
    def profile(self):
        return f"{self.name}: {self.get_academic_info()} | {self.get_sport_info()}"

# ========================================
# 3. MULTILEVEL INHERITANCE
# ========================================
class Entrepreneur:
    def __init__(self, business_name):
        self.business_name = business_name
    
    def sell_products(self):
        return f"Selling products from {self.business_name}"

class StudentEntrepreneur(Entrepreneur):
    def __init__(self, business_name, school):
        super().__init__(business_name)
        self.school = school
    
    def manage_business(self):
        return f"Managing business while studying at {self.school}"

class CrochetSeller(StudentEntrepreneur):
    def __init__(self, business_name, school, crochet_specialty):
        super().__init__(business_name, school)
        self.crochet_specialty = crochet_specialty
    
    def showcase_products(self):
        base_info = super().sell_products()
        school_info = super().manage_business()
        return f"{base_info} {school_info} Specialty: {self.crochet_specialty}"

# ========================================
# 4. HIERARCHICAL INHERITANCE
# ========================================
class SchoolOfficer:
    def __init__(self, position):
        self.position = position
    
    def lead_team(self):
        return f"Leading as {self.position}"

class ClassRep(SchoolOfficer):
    def __init__(self, position, class_name):
        super().__init__(position)
        self.class_name = class_name
    
    def organize_class(self):
        return f"{super().lead_team()} - Organizing {self.class_name} events"

class Treasurer(SchoolOfficer):
    def __init__(self, position, budget):
        super().__init__(position)
        self.budget = budget
    
    def manage_funds(self):
        return f"{super().lead_team()} - Managing ₱{self.budget:,} budget"

# ========================================
# 5. HYBRID INHERITANCE (Multiple + Hierarchical)
# ========================================
class CreativeStudent(Student):  # Hierarchical from Student
    def __init__(self, name, age, student_id, craft_type):
        super().__init__(name, age, student_id)
        self.craft_type = craft_type
    
    def create_crafts(self):
        return f"{self.name} creates {self.craft_type} masterpieces"

class BusinessStudent(Student):  # Hierarchical from Student
    def __init__(self, name, age, student_id, business_focus):
        super().__init__(name, age, student_id)
        self.business_focus = business_focus
    
    def pitch_business(self):
        return f"{self.name} pitches {self.business_focus} ideas"

class UltimateStudent(CreativeStudent, BusinessStudent):  # Multiple from both
    def __init__(self, name, age, student_id, craft_type, business_focus):
        # Initialize the shared Student base once to avoid duplicate init
        Student.__init__(self, name, age, student_id)
        # Then set attributes specific to each mixin
        self.craft_type = craft_type
        self.business_focus = business_focus
    
    def show_all_skills(self):
        return f"{self.introduce()} {self.create_crafts()} {self.pitch_business()}"

# ========================================
# DEMONSTRATION
# ========================================
print("=== 1. SINGLE INHERITANCE ===")
student = Student("Maria", 16, "STU001")
print(student.introduce())
print(student.study())
print()

print("=== 2. MULTIPLE INHERITANCE ===")
athlete = StudentAthlete("Juan", 11, "Basketball")
print(athlete.profile())
print()

print("=== 3. MULTILEVEL INHERITANCE ===")
seller = CrochetSeller("CrochetQueen", "High School", "coasters")
print(seller.showcase_products())
print()

print("=== 4. HIERARCHICAL INHERITANCE ===")
class_rep = ClassRep("Class Representative", "2B")
treasurer = Treasurer("Treasurer", 5000)
print(class_rep.organize_class())
print(treasurer.manage_funds())
print()

print("=== 5. HYBRID INHERITANCE ===")
ultimate = UltimateStudent("Ana", 17, "STU002", "bags", "handmade crafts")
print(ultimate.show_all_skills())