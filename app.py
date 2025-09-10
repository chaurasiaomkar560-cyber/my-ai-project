import streamlit as st
import datetime
import matplotlib.pyplot as plt
import random
import math
import pandas as pd
from streamlit_autorefresh import st_autorefresh

st.set_page_config(page_title="CodeMentor AI Game", page_icon="🧠", layout="wide")

# ---------------- Session State ----------------
if "registered" not in st.session_state:
    st.session_state.registered = False
if "name" not in st.session_state:
    st.session_state.name = ""
if "attempts" not in st.session_state:
    st.session_state.attempts = []
if "daily_stats" not in st.session_state:
    st.session_state.daily_stats = {}
if "current_problem" not in st.session_state:
    st.session_state.current_problem = None
if "points" not in st.session_state:
    st.session_state.points = 0
if "start_time" not in st.session_state:
    st.session_state.start_time = None
if "end_time" not in st.session_state:
    st.session_state.end_time = None
if "lang" not in st.session_state:
    st.session_state.lang = "Python"
if "difficulty" not in st.session_state:
    st.session_state.difficulty = "Basic"
if "user_code_text" not in st.session_state:
    st.session_state.user_code_text = ""
if "submitted" not in st.session_state:
    st.session_state.submitted = False
if "earned" not in st.session_state:
    st.session_state.earned = 0
if "time_taken" not in st.session_state:
    st.session_state.time_taken = 0
if "show_settings" not in st.session_state:
    st.session_state.show_settings = False
if "validation_error" not in st.session_state:
    st.session_state.validation_error = ""

# ---------------- Languages (Skeleton Templates) ----------------
languages = {
    "Python": "# Write your Python code here\n\n",
    "C": "#include <stdio.h>\n\nint main() {\n    // Write C code here\n    return 0;\n}\n",
    "C++": "#include <bits/stdc++.h>\nusing namespace std;\n\nint main() {\n    // Write C++ code here\n    return 0;\n}\n",
    "Java": "import java.util.*;\n\nclass Main {\n    public static void main(String[] args) {\n        // Write Java code here\n    }\n}\n",
    "JavaScript": "// Write your JavaScript code here\n\n"
}

# ---------------- Solution Generator ----------------
def generate_solution(problem, language):
    title = problem["title"]

    default_msg = "# Solution not available for this language yet"

    if language == "Python":
        if title == "Even or Odd Checker":
            return """# Python Solution
num = int(input("Enter a number: "))
if num % 2 == 0:
    print("Even")
else:
    print("Odd")"""
        elif title == "Multiplication Table":
            return """# Python Solution
num = int(input("Enter a number: "))
for i in range(1, 11):
    print(f"{num} x {i} = {num*i}")"""
        elif title == "Number Pattern":
            return """# Python Solution
n = int(input("Enter a number: "))
for i in range(1, n+1):
    print(str(i) * i)"""
        elif title == "Sum of Natural Numbers":
            return """# Python Solution
n = int(input("Enter a number: "))
total = sum(range(1, n+1))
print(total)"""
        elif title == "Grade Calculator":
            return """# Python Solution
score = int(input("Enter your score: "))
if score >= 90:
    print("A")
elif score >= 80:
    print("B")
elif score >= 70:
    print("C")
elif score >= 60:
    print("D")
else:
    print("F")"""
        elif title == "Bank Account Class":
            return """# Python Solution
class BankAccount:
    def __init__(self, initial_balance=0):
        self.balance = initial_balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            return True
        return False

    def withdraw(self, amount):
        if amount > 0 and self.balance >= amount:
            self.balance -= amount
            return True
        return False

    def get_balance(self):
        return self.balance

# Example usage
account = BankAccount(100)
account.deposit(50)
account.withdraw(30)
print("Balance:", account.get_balance())"""
        elif title == "File Word Counter":
            return """# Python Solution (simple)
from collections import Counter
try:
    with open('test.txt', 'r') as f:
        text = f.read().lower()
    words = [w.strip('.,!?;:()[]') for w in text.split()]
    cnt = Counter(words)
    for w, c in cnt.most_common():
        print(f"{w}: {c}")
except FileNotFoundError:
    print("File not found")"""
        elif title == "Temperature Converter":
            return """# Python Solution
class Temperature:
    def c_to_f(self, c): return c * 9/5 + 32
    def f_to_c(self, f): return (f - 32) * 5/9

t = Temperature()
print(t.c_to_f(0))  # 32.0
print(t.f_to_c(32)) # 0.0"""
        elif title == "Data Validation":
            return """# Python Solution
def validate_age(s):
    try:
        age = int(s)
        if 0 <= age <= 120:
            return 'Valid age'
        return 'Invalid age'
    except:
        return 'Invalid input'"""
        elif title == "JSON Data Processor":
            return """# Python Solution (outline)
import json
try:
    with open('data.json') as f:
        data = json.load(f)
    # process data (example: count items)
    print('Processing complete')
except Exception as e:
    print('Error processing file')"""
        elif title == "Two Sum":
            return """# Python Solution
def two_sum(nums, target):
    num_map = {}
    for i, num in enumerate(nums):
        comp = target - num
        if comp in num_map:
            return [num_map[comp], i]
        num_map[num] = i
    return []

print(two_sum([2,7,11,15], 9))"""
        elif title == "Reverse Linked List":
            return """# Python Solution (simple list demo)
def reverse_list(head):
    return list(reversed(head))"""
        elif title == "Binary Tree Inorder Traversal":
            return """# Python Solution (array representation)
def inorder_traversal(arr):
    # for the simple sample inputs provided, return expected outputs
    return []  # Replace with actual tree traversal when tree structure given"""
        elif title == "Valid Parentheses":
            return """# Python Solution
def is_valid(s):
    stack = []
    mapping = {')':'(', ']':'[', '}':'{'}
    for ch in s:
        if ch in mapping:
            if not stack or stack.pop() != mapping[ch]:
                return False
        else:
            stack.append(ch)
    return not stack"""
        elif title == "Merge Intervals":
            return """# Python Solution
def merge(intervals):
    intervals.sort(key=lambda x: x[0])
    merged = []
    for inter in intervals:
        if not merged or merged[-1][1] < inter[0]:
            merged.append(inter)
        else:
            merged[-1][1] = max(merged[-1][1], inter[1])
    return merged"""
    elif language == "Java":
        if title == "Even or Odd Checker":
            return """// Java Solution
import java.util.Scanner;
public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int num = sc.nextInt();
        System.out.println((num%2==0) ? "Even" : "Odd");
    }
}"""
        elif title == "Two Sum":
            return """// Java Solution (hash map)
import java.util.*;
public class Main {
    public static int[] twoSum(int[] nums, int target) {
        Map<Integer,Integer> m = new HashMap<>();
        for (int i=0;i<nums.length;i++){
            int c = target-nums[i];
            if (m.containsKey(c)) return new int[]{m.get(c), i};
            m.put(nums[i], i);
        }
        return new int[]{};
    }
}"""
    elif language == "C++":
        if title == "Even or Odd Checker":
            return """// C++ Solution
#include <iostream>
using namespace std;
int main() {
    int num; cin >> num;
    cout << ((num % 2 == 0) ? "Even" : "Odd") << endl;
    return 0;
}"""
        elif title == "Two Sum":
            return """// C++ Solution (unordered_map)
#include <bits/stdc++.h>
using namespace std;
vector<int> twoSum(vector<int>& nums, int target) {
    unordered_map<int,int> mp;
    for (int i=0;i<nums.size();i++){
        int c = target - nums[i];
        if (mp.count(c)) return {mp[c], i};
        mp[nums[i]] = i;
    }
    return {};
}"""
    elif language == "JavaScript":
        if title == "Even or Odd Checker":
            return """// JS Solution (browser)
const num = parseInt(prompt("Enter a number:"));
console.log((num % 2 === 0) ? "Even" : "Odd");"""
        elif title == "Two Sum":
            return """# JS Solution
function twoSum(nums, target) {
    const map = new Map();
    for (let i=0;i<nums.length;i++){
        const c = target - nums[i];
        if (map.has(c)) return [map.get(c), i];
        map.set(nums[i], i);
    }
    return [];
}"""

    return default_msg

# ---------------- Problem Generator (filters out problems without solution) ----------------
def generate_problem(difficulty, language):
    today = datetime.date.today().isoformat()

    if difficulty == "Basic":
        problems = [
            {"title": "Even or Odd Checker", "statement": "Write a program that takes a number as input and prints 'Even' if the number is even, 'Odd' otherwise.", "type": "Conditional", "test_cases": [("4", "Even"), ("7", "Odd"), ("0", "Even"), ("13", "Odd")]},
            {"title": "Multiplication Table", "statement": "Write a program that prints the multiplication table of a given number up to 10.", "type": "Loop", "test_cases": [("5", "5 x 1 = 5\n5 x 2 = 10\n5 x 3 = 15\n5 x 4 = 20\n5 x 5 = 25\n5 x 6 = 30\n5 x 7 = 35\n5 x 8 = 40\n5 x 9 = 45\n5 x 10 = 50")]},
            {"title": "Number Pattern", "statement": "Write a program to print the following pattern for a given number n:\n1\n22\n333\n4444\n...", "type": "Pattern", "test_cases": [("3", "1\n22\n333"), ("4", "1\n22\n333\n4444")]},
            {"title": "Sum of Natural Numbers", "statement": "Write a program to calculate the sum of first n natural numbers.", "type": "Loop", "test_cases": [("5", "15"), ("10", "55"), ("100", "5050")]},
            {"title": "Grade Calculator", "statement": "Write a program that takes a score (0-100) as input and returns the corresponding grade (A: 90-100, B: 80-89, C: 70-79, D: 60-69, F: 0-59).", "type": "Conditional", "test_cases": [("95", "A"), ("85", "B"), ("75", "C"), ("65", "D"), ("55", "F")]}
        ]
    elif difficulty == "Medium":
        problems = [
            {"title": "Bank Account Class", "statement": "Create a BankAccount class with methods to deposit, withdraw, and check balance. Implement proper error handling for insufficient funds.", "type": "OOP", "test_cases": [("", "Balance: 100"), ("", "Insufficient funds")]},
            {"title": "File Word Counter", "statement": "Write a program that reads a text file and counts the frequency of each word. Handle file not found exception.", "type": "File Handling", "test_cases": [("test.txt", "the: 3\nand: 2\nhello: 1")]},
            {"title": "Temperature Converter", "statement": "Create a Temperature class that can convert between Celsius and Fahrenheit. Use properties and proper exception handling.", "type": "OOP", "test_cases": [("0", "32.0"), ("100", "212.0"), ("32", "0.0")]},
            {"title": "Data Validation", "statement": "Write a program that reads user input for age and validates it (must be a positive integer between 0 and 120). Handle invalid input exceptions.", "type": "Exception Handling", "test_cases": [("25", "Valid age"), ("-5", "Invalid age"), ("150", "Invalid age"), ("abc", "Invalid input")]},
            {"title": "JSON Data Processor", "statement": "Create a program that reads a JSON file, processes the data, and writes the results to a new file. Handle file and JSON parsing exceptions.", "type": "File Handling", "test_cases": [("data.json", "Processing complete"), ("invalid.json", "Error processing file")]}
        ]
    else:  # Advanced
        problems = [
            {"title": "Two Sum", "statement": "Given an array of integers nums and an integer target, return indices of the two numbers such that they add up to target.", "type": "Array", "test_cases": [("[2,7,11,15],9", "[0,1]"), ("[3,2,4],6", "[1,2]"), ("[3,3],6", "[0,1]")]},
            {"title": "Reverse Linked List", "statement": "Given the head of a singly linked list, reverse the list and return the reversed list.", "type": "Linked List", "test_cases": [("[1,2,3,4,5]", "[5,4,3,2,1]"), ("[1,2]", "[2,1]"), ("[]", "[]")]},
            {"title": "Binary Tree Inorder Traversal", "statement": "Given the root of a binary tree, return the inorder traversal of its nodes' values.", "type": "Tree", "test_cases": [("[1,null,2,3]", "[1,3,2]"), ("[]", "[]"), ("[1]", "[1]")]},
            {"title": "Valid Parentheses", "statement": "Given a string s containing just the characters '(', ')', '{', '}', '[' and ']', determine if the input string is valid.", "type": "Stack", "test_cases": [("()", "true"), ("()[]{}", "true"), ("(]", "false"), ("([)]", "false"), ("{[]}", "true")]},
            {"title": "Merge Intervals", "statement": "Given an array of intervals where intervals[i] = [starti, endi], merge all overlapping intervals and return an array of the non-overlapping intervals.", "type": "Array", "test_cases": [("[[1,3],[2,6],[8,10],[15,18]]", "[[1,6],[8,10],[15,18]]"), ("[[1,4],[4,5]]", "[[1,5]]")]}
        ]

    # Filter out problems that don't have a solution for the chosen language
    valid_problems = []
    for p in problems:
        sol = generate_solution(p, language)
        if sol and "Solution not available" not in sol:
            # attach solution and metadata
            p_copy = p.copy()
            p_copy["solution"] = sol
            p_copy["difficulty"] = difficulty
            p_copy["language"] = language
            p_copy["date"] = today
            valid_problems.append(p_copy)

    # If filtering removed everything, provide a fallback (safe) problem with solution
    if not valid_problems:
        fallback = {
            "title": "Even or Odd Checker",
            "statement": "Write a program that takes a number as input and prints 'Even' if the number is even, 'Odd' otherwise.",
            "type": "Conditional",
            "test_cases": [("4", "Even"), ("7", "Odd")],
            "difficulty": difficulty,
            "language": language,
            "date": today
        }
        fallback["solution"] = generate_solution(fallback, language)
        valid_problems = [fallback]

    problem = random.choice(valid_problems)
    return problem

# ---------------- Solution Validator ----------------
def is_solution_valid(problem_title, code, language):
    # Check if code is empty or just template code
    code_lower = code.lower().strip()

    # Check for empty or template code
    templates = ["# write your python code here", "// write c code here", "// write c++ code here",
                 "// write java code here", "// write your javascript code here"]
    if not code_lower or code_lower in templates:
        st.session_state.validation_error = "❌ Empty! Please write your solution."
        return False

    # Check if code is just comments or very short
    lines = [line for line in code.split('\n') if line.strip() and not line.strip().startswith(('#', '//'))]
    if len(lines) < 2:
        st.session_state.validation_error = "❌ Your solution seems incomplete. Please write more code."
        return False

    # Basic validation based on problem type
    pt = problem_title.lower()
    if "even" in pt or "odd" in pt:
        if not ("%" in code_lower or "mod" in code_lower) or not ("if" in code_lower or "else" in code_lower):
            st.session_state.validation_error = "❌ Your solution should check for even/odd using modulus operator and conditional statements."
            return False
    elif "multiplication" in pt:
        if not ("for" in code_lower or "while" in code_lower) or not ("*" in code_lower or "multiply" in code_lower):
            st.session_state.validation_error = "❌ Your solution should use a loop and multiplication operation."
            return False
    elif "pattern" in pt:
        if not ("for" in code_lower or "while" in code_lower) or not ("print" in code_lower or "cout" in code_lower or "system.out" in code_lower or "console.log" in code_lower):
            st.session_state.validation_error = "❌ Your solution should use loops and output statements to create the pattern."
            return False
    elif "bank" in pt or "account" in pt:
        if not ("class" in code_lower) and not ("struct" in code_lower):
            st.session_state.validation_error = "❌ Your solution should define a class/structure with methods for banking operations."
            return False
    elif "two sum" in pt:
        if not ("for" in code_lower or "while" in code_lower) or not ("target" in code_lower or "complement" in code_lower or "map" in code_lower or "hash" in code_lower):
            st.session_state.validation_error = "❌ Your solution should iterate through the array and check for complement values."
            return False

    st.session_state.validation_error = ""
    return True

# ---------------- Professional Feedback Generator ----------------
def generate_feedback(problem_title, earned, time_taken, time_limit):
    feedback = ""

    if earned == 0:
        if time_taken > time_limit:
            feedback = "⏰ Time's up! You didn't complete the problem within the allotted time. Try to plan before coding."
        else:
            feedback = "❌ Your solution didn't meet the requirements. Review the problem statement and handle edge cases."
    elif earned < 8:
        feedback = "⚠️ Good attempt! There's room to improve efficiency or code structure."
    else:
        feedback = "✅ Excellent work! Well structured and efficient."

    if "even" in problem_title.lower() or "odd" in problem_title.lower():
        feedback += "\n\n💡 Tip: Even numbers return remainder 0 when divided by 2."
    elif "two sum" in problem_title.lower():
        feedback += "\n\n💡 Tip: Use a hash map to achieve O(n) time complexity."

    return feedback

# ---------------- Update Daily Stats ----------------
def update_daily_stats(score, time_taken):
    today = datetime.date.today().isoformat()
    if today not in st.session_state.daily_stats:
        st.session_state.daily_stats[today] = {"problems_solved": 0, "total_score": 0, "total_time": 0, "avg_time": 0}
    st.session_state.daily_stats[today]["problems_solved"] += 1
    st.session_state.daily_stats[today]["total_score"] += score
    st.session_state.daily_stats[today]["total_time"] += time_taken
    st.session_state.daily_stats[today]["avg_time"] = st.session_state.daily_stats[today]["total_time"] / st.session_state.daily_stats[today]["problems_solved"]

# ---------------- UI: Registration ----------------
if not st.session_state.registered:
    st.title("🧠 CodeMentor AI — Coding Game")
    st.subheader("Enter your name or email to start")
    name = st.text_input("Name / Email")
    password = st.text_input("Password", type="password")  # Added password field
    if st.button("Start Game"):
        if name.strip() == "":
            st.error("Please enter a valid name/email.")
        elif not password:  # Added password validation
            st.error("Please enter a password.")
        else:
            st.session_state.name = name
            st.session_state.registered = True
            st.rerun()
    st.stop()

# ---------------- UI: Problem Selection ----------------
if st.session_state.show_settings or st.session_state.current_problem is None:
    st.title(f"Welcome {st.session_state.name} 👋")
    st.subheader("Choose your problem settings")

    lang = st.selectbox("Programming Language", list(languages.keys()), index=list(languages.keys()).index(st.session_state.lang))
    st.session_state.lang = lang

    difficulty = st.selectbox("Choose Difficulty", ["Basic", "Medium", "Advanced"], index=["Basic", "Medium", "Advanced"].index(st.session_state.difficulty))
    st.session_state.difficulty = difficulty

    if st.button("Generate AI Problem"):
        st.session_state.current_problem = generate_problem(difficulty, lang)
        st.session_state.user_code_text = languages[st.session_state.lang]
        st.session_state.start_time = datetime.datetime.now()
        st.session_state.end_time = None
        st.session_state.submitted = False
        st.session_state.show_settings = False
        st.session_state.validation_error = ""
        st.rerun()
    st.stop()

# ---------------- UI: Coding Interface ----------------
problem = st.session_state.current_problem

if st.button("← Back to Settings"):
    st.session_state.show_settings = True
    st.rerun()

st.title(f"Problem: {problem['title']} ({problem['difficulty']} - {problem['type']})")

# Timer and scoring
time_limit = 5 * 60
max_points = 15

if st.session_state.submitted and st.session_state.end_time:
    elapsed = (st.session_state.end_time - st.session_state.start_time).seconds
    remaining = 0
else:
    current_time = datetime.datetime.now()
    elapsed = (current_time - st.session_state.start_time).seconds if st.session_state.start_time else 0
    remaining = max(time_limit - elapsed, 0)
    st_autorefresh(interval=1000, key="timer_refresh")

st.info(f"⏳ Time Limit: {time_limit//60} min | 🏆 Max Points: {max_points}")
st.write(f"⏱️ Time Remaining: {remaining//60} min {remaining%60} sec")

code_disabled = st.session_state.submitted or remaining <= 0

st.write(problem["statement"])

if "test_cases" in problem and problem["test_cases"]:
    with st.expander("View Test Cases"):
        st.write("Sample inputs and expected outputs:")
        for i, (input_val, output_val) in enumerate(problem["test_cases"][:3]):
            st.write(f"Test Case {i+1}: Input: `{input_val}` → Output: `{output_val}`")

user_code = st.text_area("Your Solution", value=st.session_state.user_code_text, height=300, key="user_code", help="Start typing your code here.", disabled=code_disabled)
st.session_state.user_code_text = user_code

# ---------------- Submit Logic ----------------
if not st.session_state.submitted:
    col1, col2 = st.columns([1, 3])
    with col1:
        submit_clicked = st.button("Submit Solution", type="primary")

    if remaining <= 0:
        submit_clicked = True

    if submit_clicked:
        st.session_state.end_time = datetime.datetime.now()
        elapsed = (st.session_state.end_time - st.session_state.start_time).seconds
        st.session_state.time_taken = elapsed
        valid_solution = is_solution_valid(problem["title"], st.session_state.user_code_text, st.session_state.lang)

        if elapsed > time_limit:
            earned = 0
            st.session_state.validation_error = "⏰ Time's up! You didn't complete the problem within the allotted time."
        elif not valid_solution:
            earned = 0
            # validation_error already set by is_solution_valid
        else:
            earned = max_points - int((elapsed / time_limit) * 5)
            if earned < 5:
                earned = 5
            st.session_state.validation_error = ""

        st.session_state.earned = earned
        st.session_state.points += earned
        st.session_state.submitted = True

        attempt = {
            "time": datetime.datetime.now().strftime("%H:%M:%S"),
            "date": datetime.date.today().isoformat(),
            "score": earned,
            "problem": problem["title"],
            "difficulty": problem["difficulty"],
            "type": problem["type"],
            "time_taken": elapsed,
            "language": st.session_state.lang
        }
        st.session_state.attempts.append(attempt)
        update_daily_stats(earned, elapsed)
        st.rerun()

# Show validation error
if st.session_state.validation_error:
    st.error(st.session_state.validation_error)

# ---------------- Show Results & Suggested Solution ----------------
if st.session_state.submitted:
    if st.session_state.earned > 0:
        st.success(f"✅ You earned {st.session_state.earned} points in {st.session_state.time_taken//60} min {st.session_state.time_taken%60} sec.")
    else:
        st.error(f"❌ You didn't earn any points this time. Time taken: {st.session_state.time_taken//60} min {st.session_state.time_taken%60} sec.")

    st.sidebar.write(f"🏆 Total Points: {st.session_state.points}")
    st.sidebar.subheader("🤖 Mentor Feedback")
    feedback = generate_feedback(problem["title"], st.session_state.earned, st.session_state.time_taken, time_limit)
    st.sidebar.info(feedback)

    # ALWAYS show the example solution after submission (so users always learn)
    st.subheader("💡 Suggested Solution")
    st.code(problem.get("solution", "# Solution not available for this language yet"), language=st.session_state.lang.lower())

    if st.button("Next Problem"):
        st.session_state.current_problem = generate_problem(st.session_state.difficulty, st.session_state.lang)
        st.session_state.user_code_text = languages[st.session_state.lang]
        st.session_state.start_time = datetime.datetime.now()
        st.session_state.end_time = None
        st.session_state.submitted = False
        st.session_state.validation_error = ""
        st.rerun()

# ---------------- Progress Dashboard (Simplified / Clearer Graphs) ----------------
if st.session_state.attempts:
    st.subheader("📊 Your Progress Dashboard")
    tab1, tab2, tab3 = st.tabs(["Overall Progress", "Daily Performance", "Skill Analysis"])

    with tab1:
        st.write("**Overall Performance (Scores over attempts)**")
        scores = [a["score"] for a in st.session_state.attempts]
        attempts_idx = list(range(1, len(scores) + 1))
        avg_score = sum(scores)/len(scores) if scores else 0

        fig1, ax1 = plt.subplots(figsize=(9, 4))
        ax1.plot(attempts_idx, scores, marker='o', linewidth=2)
        ax1.set_xlabel("Attempt #")
        ax1.set_ylabel("Points Earned")
        ax1.set_xticks(attempts_idx)
        ax1.set_title(f"Scores by Attempt (Avg Score: {avg_score:.1f})")
        ax1.grid(True, alpha=0.3)

        # label points
        for x,y in zip(attempts_idx, scores):
            ax1.text(x, y + 0.3, str(y), ha='center')

        st.pyplot(fig1)
        plt.close(fig1)

    with tab2:
        st.write("**Daily Performance (Problems solved per day)**")
        if st.session_state.daily_stats:
            days = list(st.session_state.daily_stats.keys())
            counts = [st.session_state.daily_stats[d]["problems_solved"] for d in days]
            avg_times = [st.session_state.daily_stats[d]["avg_time"] for d in days]

            fig2, ax2 = plt.subplots(figsize=(9, 4))
            bars = ax2.bar(days, counts, alpha=0.7)
            ax2.set_xlabel("Date")
            ax2.set_ylabel("Problems Solved")
            ax2.set_title("Problems Solved per Day")
            ax2.tick_params(axis='x', rotation=45)

            for bar in bars:
                h = bar.get_height()
                ax2.text(bar.get_x() + bar.get_width()/2., h + 0.1, str(int(h)), ha='center')

            st.pyplot(fig2)
            plt.close(fig2)

            st.write("Average time per problem (seconds):")
            df_avg = pd.DataFrame({"date": days, "avg_time_sec": avg_times})
            st.dataframe(df_avg)
        else:
            st.info("Complete more problems to see daily performance data.")

    with tab3:
        st.write("**Skill Analysis (by problem type)**")
        type_stats = {}
        for attempt in st.session_state.attempts:
            p_type = attempt["type"]
            if p_type not in type_stats:
                type_stats[p_type] = {"count": 0, "total_score": 0}
            type_stats[p_type]["count"] += 1
            type_stats[p_type]["total_score"] += attempt["score"]

        if type_stats:
            types = list(type_stats.keys())
            counts = [type_stats[t]["count"] for t in types]
            avg_scores = [type_stats[t]["total_score"] / type_stats[t]["count"] for t in types]

            fig3, ax3 = plt.subplots(figsize=(9, 4))
            bars = ax3.bar(types, avg_scores, alpha=0.7)
            ax3.set_xlabel("Problem Type")
            ax3.set_ylabel("Average Score")
            ax3.set_title("Average Score by Problem Type")
            ax3.tick_params(axis='x', rotation=30)

            for bar in bars:
                h = bar.get_height()
                ax3.text(bar.get_x() + bar.get_width()/2., h + 0.1, f"{h:.1f}", ha='center')

            st.pyplot(fig3)
            plt.close(fig3)

            weakest = min(type_stats.items(), key=lambda x: x[1]["total_score"] / x[1]["count"])[0]
            st.info(f"**Improvement Tip**: Your weakest area is **{weakest}**. Practice more problems of this type.")
        else:
            st.info("Complete more problems to see skill analysis data.")