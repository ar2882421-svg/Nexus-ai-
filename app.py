import streamlit as st
import subprocess
import tempfile
import os
import pandas as pd
import plotly.graph_objects as go
from datetime import datetime

st.set_page_config(
    page_title="NEXUS AI",
    page_icon="🧠",
    layout="wide"
)

# ============================================================
# CSS
# ============================================================

st.markdown("""
<style>

.stApp {
    background:
    radial-gradient(circle at 15% 0%, rgba(6,182,212,.18), transparent 28%),
    radial-gradient(circle at 85% 0%, rgba(124,58,237,.20), transparent 28%),
    #020617;
    color: white;
}

.block-container {
    padding-top: 1rem;
    padding-bottom: 3rem;
}

.nexus-header {
    width: 100%;
    text-align: center;
    padding: 28px;
    margin-bottom: 15px;
    border: 1px solid rgba(34,211,238,.40);
    border-radius: 20px;
    background: rgba(15,23,42,.90);
    box-shadow:
        0 0 20px rgba(34,211,238,.15),
        0 0 50px rgba(124,58,237,.10);
}

.nexus-logo {
    color: #22d3ee !important;
    font-size: 62px !important;
    font-weight: 900 !important;
    letter-spacing: 14px !important;
    line-height: 1.2 !important;
    text-shadow:
        0 0 8px rgba(34,211,238,1),
        0 0 20px rgba(34,211,238,.7),
        0 0 40px rgba(139,92,246,.6);
}

.nexus-subtitle {
    color: #e2e8f0 !important;
    font-size: 16px;
    letter-spacing: 5px;
    margin-top: 10px;
}

.level-badge {
    text-align: center;
    background: rgba(124,58,237,.15);
    border: 1px solid #8b5cf6;
    border-radius: 12px;
    padding: 12px;
    margin-bottom: 15px;
    font-weight: bold;
    color: #c4b5fd;
}

.active-box {
    padding: 18px;
    border-radius: 15px;
    border: 2px solid #22d3ee;
    background: rgba(6,182,212,.15);
    box-shadow: 0 0 25px rgba(34,211,238,.20);
    margin-bottom: 8px;
}

.pass-box {
    padding: 18px;
    border-radius: 15px;
    border: 2px solid #22c55e;
    background: rgba(34,197,94,.12);
    margin-bottom: 8px;
}

.fail-box {
    padding: 22px;
    border-radius: 15px;
    border: 2px solid #ef4444;
    background: rgba(239,68,68,.12);
}

.lock-box {
    padding: 18px;
    border-radius: 15px;
    border: 1px solid #334155;
    background: #0f172a;
    opacity: .50;
    margin-bottom: 8px;
}

.question {
    background: rgba(15,23,42,.95);
    border-left: 5px solid #8b5cf6;
    padding: 25px;
    border-radius: 15px;
    box-shadow: 0 0 20px rgba(139,92,246,.10);
}

.terminal {
    background: #000814;
    border: 1px solid #22d3ee;
    border-radius: 15px;
    padding: 20px;
    min-height: 330px;
    color: #22c55e;
    font-family: monospace;
    box-shadow: inset 0 0 25px rgba(6,182,212,.10);
}

.complete-box {
    text-align: center;
    padding: 35px;
    border: 2px solid #facc15;
    border-radius: 20px;
    background: rgba(250,204,21,.10);
    box-shadow: 0 0 30px rgba(250,204,21,.15);
}

.stButton > button {
    width: 100%;
    border-radius: 10px;
    min-height: 46px;
    font-weight: bold;
}

div[data-testid="stMetric"] {
    background: rgba(15,23,42,.90);
    border: 1px solid #334155;
    padding: 15px;
    border-radius: 12px;
}

</style>
""", unsafe_allow_html=True)


# ============================================================
# TASK DATABASE
# ============================================================

TASK_DATABASE = {

    "EASY": [

        {
            "title": "Reverse String",
            "skill": "Strings",
            "question": "Reverse the given string.",
            "input": "ANMOL",
            "output": "LOMNA",
            "hint": "Use Python slicing.",
            "starter": """text = input()

# Write code here
""",
            "tests": [
                ("ANMOL\n", "LOMNA"),
                ("PYTHON\n", "NOHTYP"),
                ("HELLO\n", "OLLEH"),
                ("AI\n", "IA"),
                ("CODE\n", "EDOC")
            ]
        },

        {
            "title": "Count Vowels",
            "skill": "Strings",
            "question": "Count vowels in the given string.",
            "input": "ANMOL",
            "output": "2",
            "hint": "Check AEIOUaeiou.",
            "starter": """text = input()

# Write code here
""",
            "tests": [
                ("ANMOL\n", "2"),
                ("PYTHON\n", "1"),
                ("AEIOU\n", "5"),
                ("BCDFG\n", "0"),
                ("NEXUS\n", "2")
            ]
        },

        {
            "title": "Even or Odd",
            "skill": "Conditions",
            "question": "Check whether the number is Even or Odd.",
            "input": "4",
            "output": "Even",
            "hint": "Use modulo operator.",
            "starter": """n = int(input())

# Write code here
""",
            "tests": [
                ("4\n", "Even"),
                ("7\n", "Odd"),
                ("10\n", "Even"),
                ("15\n", "Odd"),
                ("2\n", "Even")
            ]
        },

        {
            "title": "Find Maximum",
            "skill": "Problem Solving",
            "question": "Read two numbers and print the maximum.",
            "input": "5 9",
            "output": "9",
            "hint": "Use max() or condition.",
            "starter": """a, b = map(int, input().split())

# Write code here
""",
            "tests": [
                ("5 9\n", "9"),
                ("10 2\n", "10"),
                ("7 7\n", "7"),
                ("1 20\n", "20"),
                ("100 50\n", "100")
            ]
        },

        {
            "title": "Square Function",
            "skill": "Functions",
            "question": "Create square(n) function that returns square of n.",
            "input": "5",
            "output": "25",
            "hint": "Return n * n.",
            "starter": """def square(n):
    pass

n = int(input())
print(square(n))
""",
            "tests": [
                ("5\n", "25"),
                ("2\n", "4"),
                ("10\n", "100"),
                ("7\n", "49"),
                ("12\n", "144")
            ]
        },

        {
            "title": "Factorial",
            "skill": "Loops",
            "question": "Find factorial of the given number.",
            "input": "5",
            "output": "120",
            "hint": "Multiply numbers from 1 to n.",
            "starter": """n = int(input())

# Write code here
""",
            "tests": [
                ("5\n", "120"),
                ("3\n", "6"),
                ("1\n", "1"),
                ("6\n", "720"),
                ("7\n", "5040")
            ]
        },

        {
            "title": "Palindrome Challenge",
            "skill": "Problem Solving",
            "question": "Check whether string is a palindrome.",
            "input": "MADAM",
            "output": "Palindrome",
            "hint": "Compare string with its reverse.",
            "starter": """text = input()

# Write code here
""",
            "tests": [
                ("MADAM\n", "Palindrome"),
                ("LEVEL\n", "Palindrome"),
                ("PYTHON\n", "Not Palindrome"),
                ("RADAR\n", "Palindrome"),
                ("NEXUS\n", "Not Palindrome")
            ]
        }
    ],


    "MEDIUM": [

        {
            "title": "Second Largest Number",
            "skill": "Lists",
            "question": "Find the second largest unique number.",
            "input": "5 1 8 3 8 6",
            "output": "6",
            "hint": "Remove duplicates and sort.",
            "starter": """numbers = list(map(int, input().split()))

# Write code here
""",
            "tests": [
                ("5 1 8 3 8 6\n", "6"),
                ("10 20 30 40\n", "30"),
                ("5 5 4 3\n", "4"),
                ("9 1 7 6\n", "7"),
                ("100 50 90\n", "90")
            ]
        },

        {
            "title": "Character Frequency",
            "skill": "Dictionaries",
            "question": "Count frequency of character 'a'.",
            "input": "banana",
            "output": "3",
            "hint": "Use count() or dictionary.",
            "starter": """text = input()

# Write code here
""",
            "tests": [
                ("banana\n", "3"),
                ("apple\n", "1"),
                ("aaaa\n", "4"),
                ("python\n", "0"),
                ("anmol\n", "1")
            ]
        },

        {
            "title": "Prime Number",
            "skill": "Loops",
            "question": "Check whether the number is Prime.",
            "input": "7",
            "output": "Prime",
            "hint": "Check divisibility from 2 onwards.",
            "starter": """n = int(input())

# Write code here
""",
            "tests": [
                ("7\n", "Prime"),
                ("10\n", "Not Prime"),
                ("13\n", "Prime"),
                ("21\n", "Not Prime"),
                ("2\n", "Prime")
            ]
        },

        {
            "title": "Remove Duplicates",
            "skill": "Lists",
            "question": "Print sorted unique numbers.",
            "input": "4 2 4 1 2",
            "output": "1 2 4",
            "hint": "Use set() and sorted().",
            "starter": """numbers = list(map(int, input().split()))

# Write code here
""",
            "tests": [
                ("4 2 4 1 2\n", "1 2 4"),
                ("5 5 5\n", "5"),
                ("3 1 2\n", "1 2 3"),
                ("9 7 9 6\n", "6 7 9"),
                ("10 2 10 3\n", "2 3 10")
            ]
        },

        {
            "title": "Fibonacci Series",
            "skill": "Loops",
            "question": "Print first n Fibonacci numbers.",
            "input": "5",
            "output": "0 1 1 2 3",
            "hint": "Update two variables a and b.",
            "starter": """n = int(input())

# Write code here
""",
            "tests": [
                ("5\n", "0 1 1 2 3"),
                ("3\n", "0 1 1"),
                ("1\n", "0"),
                ("6\n", "0 1 1 2 3 5"),
                ("7\n", "0 1 1 2 3 5 8")
            ]
        },

        {
            "title": "Word Counter",
            "skill": "Strings",
            "question": "Count number of words in the sentence.",
            "input": "NEXUS AI SYSTEM",
            "output": "3",
            "hint": "Use split().",
            "starter": """text = input()

# Write code here
""",
            "tests": [
                ("NEXUS AI SYSTEM\n", "3"),
                ("HELLO WORLD\n", "2"),
                ("PYTHON\n", "1"),
                ("I LOVE AI\n", "3"),
                ("CODE EVERY DAY\n", "3")
            ]
        },

        {
            "title": "Unique Sum Challenge",
            "skill": "Problem Solving",
            "question": "Find sum of unique numbers.",
            "input": "1 2 2 3 4",
            "output": "10",
            "hint": "Convert list into set.",
            "starter": """numbers = list(map(int, input().split()))

# Write code here
""",
            "tests": [
                ("1 2 2 3 4\n", "10"),
                ("5 5 5\n", "5"),
                ("1 2 3\n", "6"),
                ("10 20 10\n", "30"),
                ("7 8 7 9\n", "24")
            ]
        }
    ],


    "HARD": [

        {
            "title": "Binary Search",
            "skill": "Algorithms",
            "question": "Find target index using Binary Search.",
            "input": "1 3 5 7 9 then 7",
            "output": "3",
            "hint": "Use low, high and mid.",
            "starter": """arr = list(map(int, input().split()))
target = int(input())

# Write code here
""",
            "tests": [
                ("1 3 5 7 9\n7\n", "3"),
                ("2 4 6 8\n2\n", "0"),
                ("1 2 3\n5\n", "-1"),
                ("10 20 30\n30\n", "2"),
                ("5 10 15\n10\n", "1")
            ]
        },

        {
            "title": "Anagram Detector",
            "skill": "Strings",
            "question": "Check whether two strings are anagrams.",
            "input": "listen then silent",
            "output": "Anagram",
            "hint": "Compare sorted strings.",
            "starter": """a = input()
b = input()

# Write code here
""",
            "tests": [
                ("listen\nsilent\n", "Anagram"),
                ("hello\nworld\n", "Not Anagram"),
                ("evil\nvile\n", "Anagram"),
                ("python\ntyphon\n", "Anagram"),
                ("nexus\nai\n", "Not Anagram")
            ]
        },

        {
            "title": "Maximum Subarray Sum",
            "skill": "Algorithms",
            "question": "Find maximum contiguous subarray sum.",
            "input": "-2 1 -3 4 -1 2 1 -5 4",
            "output": "6",
            "hint": "Use Kadane's Algorithm.",
            "starter": """arr = list(map(int, input().split()))

# Write code here
""",
            "tests": [
                ("-2 1 -3 4 -1 2 1 -5 4\n", "6"),
                ("1 2 3\n", "6"),
                ("-1 -2 -3\n", "-1"),
                ("5 -2 3\n", "6"),
                ("4 -1 2 1\n", "6")
            ]
        },

        {
            "title": "Balanced Parentheses",
            "skill": "Stack",
            "question": "Check whether brackets are balanced.",
            "input": "{[()]}",
            "output": "Balanced",
            "hint": "Use stack.",
            "starter": """text = input()

# Write code here
""",
            "tests": [
                ("{[()]}\n", "Balanced"),
                ("{[(])}\n", "Not Balanced"),
                ("()\n", "Balanced"),
                ("((\n", "Not Balanced"),
                ("[{}]\n", "Balanced")
            ]
        },

        {
            "title": "Merge Sorted Lists",
            "skill": "Algorithms",
            "question": "Merge two sorted lists and print sorted result.",
            "input": "1 3 5 then 2 4 6",
            "output": "1 2 3 4 5 6",
            "hint": "Use two pointers or sorting.",
            "starter": """a = list(map(int, input().split()))
b = list(map(int, input().split()))

# Write code here
""",
            "tests": [
                ("1 3 5\n2 4 6\n", "1 2 3 4 5 6"),
                ("1 2\n3 4\n", "1 2 3 4"),
                ("5 10\n1 7\n", "1 5 7 10"),
                ("1\n2\n", "1 2"),
                ("2 6 9\n3 5 8\n", "2 3 5 6 8 9")
            ]
        },

        {
            "title": "Longest Word",
            "skill": "Problem Solving",
            "question": "Print the longest word in the sentence.",
            "input": "NEXUS artificial intelligence",
            "output": "intelligence",
            "hint": "Use max with key=len.",
            "starter": """words = input().split()

# Write code here
""",
            "tests": [
                ("NEXUS artificial intelligence\n", "intelligence"),
                ("I love python\n", "python"),
                ("code every day\n", "every"),
                ("machine learning system\n", "learning"),
                ("AI is powerful\n", "powerful")
            ]
        },

        {
            "title": "Hard Final Challenge",
            "skill": "Algorithms",
            "question": "Find the first non-repeating character.",
            "input": "aabbcdde",
            "output": "c",
            "hint": "Count frequency of each character.",
            "starter": """text = input()

# Write code here
""",
            "tests": [
                ("aabbcdde\n", "c"),
                ("swiss\n", "w"),
                ("aabbc\n", "c"),
                ("nexus\n", "n"),
                ("aabbccd\n", "d")
            ]
        }
    ],


    "EXTREME": [

        {
            "title": "Longest Common Prefix",
            "skill": "Advanced Algorithms",
            "question": "Find longest common prefix of words.",
            "input": "flower flow flight",
            "output": "fl",
            "hint": "Compare characters position by position.",
            "starter": """words = input().split()

# Write code here
""",
            "tests": [
                ("flower flow flight\n", "fl"),
                ("dog racecar car\n", ""),
                ("interview internet internal\n", "inter"),
                ("python pycharm pytest\n", "py"),
                ("nexus next new\n", "ne")
            ]
        },

        {
            "title": "Matrix Diagonal Sum",
            "skill": "Matrix",
            "question": "Find primary diagonal sum of square matrix.",
            "input": "3 then matrix rows",
            "output": "15",
            "hint": "Add matrix[i][i].",
            "starter": """n = int(input())
matrix = []

for _ in range(n):
    matrix.append(list(map(int, input().split())))

# Write code here
""",
            "tests": [
                ("3\n1 2 3\n4 5 6\n7 8 9\n", "15"),
                ("2\n1 2\n3 4\n", "5"),
                ("1\n7\n", "7"),
                ("3\n2 0 0\n0 3 0\n0 0 4\n", "9"),
                ("2\n10 1\n2 20\n", "30")
            ]
        },

        {
            "title": "Recursive Fibonacci",
            "skill": "Recursion",
            "question": "Find nth Fibonacci number using function.",
            "input": "7",
            "output": "13",
            "hint": "Use recursive or iterative function.",
            "starter": """def fibonacci(n):
    pass

n = int(input())
print(fibonacci(n))
""",
            "tests": [
                ("7\n", "13"),
                ("0\n", "0"),
                ("1\n", "1"),
                ("5\n", "5"),
                ("10\n", "55")
            ]
        },

        {
            "title": "Two Sum",
            "skill": "Advanced Algorithms",
            "question": "Print indices of two numbers whose sum equals target.",
            "input": "2 7 11 15 then 9",
            "output": "0 1",
            "hint": "Use dictionary for fast lookup.",
            "starter": """arr = list(map(int, input().split()))
target = int(input())

# Write code here
""",
            "tests": [
                ("2 7 11 15\n9\n", "0 1"),
                ("3 2 4\n6\n", "1 2"),
                ("3 3\n6\n", "0 1"),
                ("1 5 8 10\n15\n", "1 3"),
                ("4 6 2 8\n10\n", "0 1")
            ]
        },

        {
            "title": "Run Length Encoding",
            "skill": "Compression Logic",
            "question": "Compress repeated characters using counts.",
            "input": "aaabbc",
            "output": "a3b2c1",
            "hint": "Count consecutive characters.",
            "starter": """text = input()

# Write code here
""",
            "tests": [
                ("aaabbc\n", "a3b2c1"),
                ("aaaa\n", "a4"),
                ("abc\n", "a1b1c1"),
                ("aabbaa\n", "a2b2a2"),
                ("xxxyzz\n", "x3y1z2")
            ]
        },

        {
            "title": "Rotate Array",
            "skill": "Advanced Algorithms",
            "question": "Rotate array right by k positions.",
            "input": "1 2 3 4 5 then 2",
            "output": "4 5 1 2 3",
            "hint": "Use slicing and k modulo length.",
            "starter": """arr = list(map(int, input().split()))
k = int(input())

# Write code here
""",
            "tests": [
                ("1 2 3 4 5\n2\n", "4 5 1 2 3"),
                ("1 2 3\n1\n", "3 1 2"),
                ("1 2 3 4\n4\n", "1 2 3 4"),
                ("5 6 7\n2\n", "6 7 5"),
                ("10 20 30 40\n3\n", "20 30 40 10")
            ]
        },

        {
            "title": "NEXUS Final Intelligence Challenge",
            "skill": "Advanced Algorithms",
            "question": "Find length of longest substring without repeating characters.",
            "input": "abcabcbb",
            "output": "3",
            "hint": "Use sliding window and set.",
            "starter": """text = input()

# Write code here
""",
            "tests": [
                ("abcabcbb\n", "3"),
                ("bbbbb\n", "1"),
                ("pwwkew\n", "3"),
                ("abcdef\n", "6"),
                ("abba\n", "2")
            ]
        }
    ]
}


# ============================================================
# SESSION STATE
# ============================================================

def initialize_state():

    defaults = {
        "started": False,
        "difficulty": "EASY",
        "selected_task": 0,
        "unlocked": 0,
        "completed": [],
        "result": None,
        "history": [0],
        "logs": [
            "NEXUS CORE INITIALIZED",
            "MISSION ENGINE ONLINE",
            "DIFFICULTY ENGINE READY"
        ],
        "skills": {}
    }

    for key, value in defaults.items():

        if key not in st.session_state:
            st.session_state[key] = value


initialize_state()


# ============================================================
# FUNCTIONS
# ============================================================

def get_tasks():
    return TASK_DATABASE[
        st.session_state.difficulty
    ]


def reset_mission():

    st.session_state.started = False
    st.session_state.selected_task = 0
    st.session_state.unlocked = 0
    st.session_state.completed = []
    st.session_state.result = None
    st.session_state.history = [0]

    st.session_state.logs = [
        "NEXUS CORE INITIALIZED",
        "MISSION ENGINE ONLINE"
    ]

    st.session_state.skills = {}


def add_log(message):

    current_time = datetime.now().strftime(
        "%H:%M:%S"
    )

    st.session_state.logs.append(
        f"{current_time} > {message}"
    )


def create_skill_model(tasks):

    skills = {}

    for task in tasks:

        skill = task["skill"]

        if skill not in skills:
            skills[skill] = 30

    return skills


def run_code(code, test_input):

    path = None

    try:

        with tempfile.NamedTemporaryFile(
            mode="w",
            suffix=".py",
            delete=False,
            encoding="utf-8"
        ) as file:

            file.write(code)
            path = file.name

        process = subprocess.run(
            ["python", path],
            input=test_input,
            capture_output=True,
            text=True,
            timeout=4
        )

        if process.returncode != 0:

            return False, "", process.stderr

        return (
            True,
            process.stdout.strip(),
            ""
        )

    except subprocess.TimeoutExpired:

        return (
            False,
            "",
            "Time Limit Exceeded"
        )

    except Exception as error:

        return (
            False,
            "",
            str(error)
        )

    finally:

        if path and os.path.exists(path):
            os.remove(path)


def test_solution(code, task):

    passed = 0
    rows = []
    error_message = ""

    for number, test in enumerate(
        task["tests"],
        start=1
    ):

        test_input = test[0]
        expected = test[1]

        success, actual, error = run_code(
            code,
            test_input
        )

        if not success:

            error_message = error

            rows.append({
                "Test": number,
                "Status": "ERROR",
                "Expected": expected,
                "Actual": "Runtime Error"
            })

            break

        if actual == expected:

            passed += 1
            status = "PASSED"

        else:

            status = "FAILED"

        rows.append({
            "Test": number,
            "Status": status,
            "Expected": expected,
            "Actual": actual
        })

    total = len(task["tests"])

    score = int(
        passed / total * 100
    )

    return {
        "passed": passed,
        "total": total,
        "score": score,
        "success": passed == total,
        "rows": rows,
        "error": error_message
    }


# ============================================================
# HEADER
# ============================================================

st.markdown("""
<div class="nexus-header">

<div class="nexus-logo">
NEXUS AI
</div>

<div class="nexus-subtitle">
AUTONOMOUS ADAPTIVE CODING INTELLIGENCE
</div>

</div>
""", unsafe_allow_html=True)


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:

    st.title("🎯 MISSION CONTROL")

    if not st.session_state.started:

        difficulty = st.selectbox(
            "⚡ SELECT DIFFICULTY",
            [
                "EASY",
                "MEDIUM",
                "HARD",
                "EXTREME"
            ]
        )

        st.session_state.difficulty = difficulty

        difficulty_info = {

            "EASY":
            "🟢 Beginner Python Mission",

            "MEDIUM":
            "🟡 Intermediate Coding Mission",

            "HARD":
            "🔴 Algorithm Mission",

            "EXTREME":
            "💀 NEXUS Intelligence Challenge"
        }

        st.info(
            difficulty_info[difficulty]
        )

        st.write(
            f"📋 Total Tasks: "
            f"{len(TASK_DATABASE[difficulty])}"
        )

        if st.button(
            "🚀 INITIALIZE MISSION"
        ):

            st.session_state.started = True

            st.session_state.selected_task = 0
            st.session_state.unlocked = 0
            st.session_state.completed = []
            st.session_state.result = None
            st.session_state.history = [0]

            tasks = get_tasks()

            st.session_state.skills = (
                create_skill_model(tasks)
            )

            st.session_state.logs = [
                "NEXUS CORE INITIALIZED"
            ]

            add_log(
                f"{difficulty} MISSION SELECTED"
            )

            add_log(
                "MISSION PATH GENERATED"
            )

            add_log(
                "TASK 1 UNLOCKED"
            )

            st.rerun()

    else:

        st.markdown(
            f"""
            <div class="level-badge">
            ACTIVE LEVEL<br>
            {st.session_state.difficulty}
            </div>
            """,
            unsafe_allow_html=True
        )

        if st.button(
            "🔄 CHANGE DIFFICULTY"
        ):

            reset_mission()
            st.rerun()

    st.divider()

    st.subheader("🧠 NEXUS MODULES")

    st.write("🟢 Mission Engine")
    st.write("🟢 Difficulty Controller")
    st.write("🟢 Task Lock System")
    st.write("🟢 Hidden Test Engine")
    st.write("🟢 Skill Intelligence")
    st.write("🟢 Decision Stream")


# ============================================================
# START SCREEN
# ============================================================

if not st.session_state.started:

    st.markdown("""
    <div class="question">

    <h1>🧠 SELECT YOUR NEXUS MISSION</h1>

    NEXUS AI creates a controlled coding path based
    on your selected difficulty.

    <br><br>

    🟢 <b>EASY</b> — Python fundamentals

    <br>

    🟡 <b>MEDIUM</b> — Lists, dictionaries and logic

    <br>

    🔴 <b>HARD</b> — Algorithms and problem solving

    <br>

    💀 <b>EXTREME</b> — Advanced coding intelligence

    <br><br>

    Select difficulty from Mission Control and
    initialize your mission.

    </div>
    """, unsafe_allow_html=True)

    st.stop()


# ============================================================
# ACTIVE MISSION
# ============================================================

TASKS = get_tasks()

completed_count = len(
    st.session_state.completed
)

progress = int(
    completed_count / len(TASKS) * 100
)

if st.session_state.skills:

    weak_skill = min(
        st.session_state.skills,
        key=st.session_state.skills.get
    )

    average_score = int(
        sum(st.session_state.skills.values())
        / len(st.session_state.skills)
    )

else:

    weak_skill = "Analyzing"
    average_score = 0


m1, m2, m3, m4 = st.columns(4)

m1.metric(
    "MISSION PROGRESS",
    f"{progress}%"
)

m2.metric(
    "TASKS COMPLETED",
    f"{completed_count}/{len(TASKS)}"
)

m3.metric(
    "CURRENT WEAKNESS",
    weak_skill
)

m4.metric(
    "AI SKILL SCORE",
    average_score
)

st.divider()


# ============================================================
# ROADMAP + WORKSPACE
# ============================================================

roadmap_column, workspace_column = st.columns(
    [1, 2.2]
)


with roadmap_column:

    st.subheader("🗺️ MISSION ROADMAP")

    for index, task in enumerate(TASKS):

        if index in st.session_state.completed:

            st.markdown(
                f"""
                <div class="pass-box">

                ✅ TASK {index + 1} PASSED

                <br>

                <b>{task["title"]}</b>

                </div>
                """,
                unsafe_allow_html=True
            )

            if st.button(
                f"OPEN TASK {index + 1}",
                key=f"completed_{index}"
            ):

                st.session_state.selected_task = index
                st.session_state.result = None

                st.rerun()

        elif index <= st.session_state.unlocked:

            status = (
                "ACTIVE"
                if index ==
                st.session_state.selected_task
                else "UNLOCKED"
            )

            st.markdown(
                f"""
                <div class="active-box">

                🔓 TASK {index + 1} {status}

                <br>

                <b>{task["title"]}</b>

                </div>
                """,
                unsafe_allow_html=True
            )

            if index != st.session_state.selected_task:

                if st.button(
                    f"SELECT TASK {index + 1}",
                    key=f"select_{index}"
                ):

                    st.session_state.selected_task = index
                    st.session_state.result = None

                    add_log(
                        f"TASK {index + 1} SELECTED"
                    )

                    st.rerun()

        else:

            st.markdown(
                f"""
                <div class="lock-box">

                🔒 TASK {index + 1} LOCKED

                <br>

                <b>{task["title"]}</b>

                </div>
                """,
                unsafe_allow_html=True
            )


with workspace_column:

    selected_index = (
        st.session_state.selected_task
    )

    task = TASKS[selected_index]

    st.subheader(
        f"⚡ ACTIVE CODING MISSION — "
        f"TASK {selected_index + 1}"
    )

    st.markdown(
        f"""
        <div class="question">

        <h2>{task["title"]}</h2>

        <b>MISSION OBJECTIVE</b>

        <br><br>

        {task["question"]}

        <br><br>

        <b>EXPECTED INPUT</b>

        <br>

        {task["input"]}

        <br><br>

        <b>EXPECTED OUTPUT</b>

        <br>

        {task["output"]}

        <br><br>

        💡 <b>NEXUS HINT</b>

        <br>

        {task["hint"]}

        </div>
        """,
        unsafe_allow_html=True
    )

    editor_key = (
        f"{st.session_state.difficulty}_"
        f"editor_{selected_index}"
    )

    if editor_key not in st.session_state:

        st.session_state[editor_key] = (
            task["starter"]
        )

    code = st.text_area(
        "💻 WRITE YOUR PYTHON CODE",
        height=320,
        key=editor_key
    )

    already_completed = (
        selected_index
        in st.session_state.completed
    )

    if already_completed:

        st.success(
            "✅ TASK ALREADY COMPLETED"
        )

    else:

        if st.button(
            "🧠 ANALYZE & SUBMIT",
            key=f"submit_{selected_index}"
        ):

            add_log(
                f"TASK {selected_index + 1} "
                f"CODE RECEIVED"
            )

            add_log(
                "RUNNING HIDDEN TEST ENGINE"
            )

            result = test_solution(
                code,
                task
            )

            st.session_state.result = result

            if result["success"]:

                add_log(
                    "ALL 5 TEST CASES PASSED"
                )

                add_log(
                    f"TASK {selected_index + 1} "
                    f"VERIFIED"
                )

                if selected_index not in (
                    st.session_state.completed
                ):

                    st.session_state.completed.append(
                        selected_index
                    )

                    skill = task["skill"]

                    old_score = (
                        st.session_state.skills[skill]
                    )

                    new_score = min(
                        100,
                        old_score + 12
                    )

                    st.session_state.skills[skill] = (
                        new_score
                    )

                    add_log(
                        f"{skill.upper()} SCORE "
                        f"{old_score} → {new_score}"
                    )

                if selected_index + 1 < len(TASKS):

                    st.session_state.unlocked = max(
                        st.session_state.unlocked,
                        selected_index + 1
                    )

                    add_log(
                        f"TASK {selected_index + 2} "
                        f"UNLOCKED"
                    )

                else:

                    add_log(
                        "MISSION COMPLETE"
                    )

                new_progress = int(
                    len(st.session_state.completed)
                    / len(TASKS)
                    * 100
                )

                if (
                    st.session_state.history[-1]
                    != new_progress
                ):

                    st.session_state.history.append(
                        new_progress
                    )

            else:

                add_log(
                    f"{result['passed']}/"
                    f"{result['total']} TESTS PASSED"
                )

                add_log(
                    "TASK SOLUTION REJECTED"
                )

                add_log(
                    "NEXT TASK REMAINS LOCKED"
                )

            st.rerun()


# ============================================================
# RESULT
# ============================================================

st.divider()

if st.session_state.result:

    result = st.session_state.result

    if result["success"]:

        st.markdown(
            f"""
            <div class="pass-box">

            <h1>✅ TASK PASSED</h1>

            <h2>
            TASK SCORE: {result["score"]}%
            </h2>

            Test Cases Passed:

            <b>
            {result["passed"]}/{result["total"]}
            </b>

            <br><br>

            🧠 NEXUS DECISION:

            SOLUTION VERIFIED.

            <br>

            🔓 NEXT MISSION TASK UNLOCKED.

            </div>
            """,
            unsafe_allow_html=True
        )

        current_selected = (
            st.session_state.selected_task
        )

        if current_selected + 1 < len(TASKS):

            if st.button(
                f"➡️ CONTINUE TO TASK "
                f"{current_selected + 2}"
            ):

                st.session_state.selected_task = (
                    current_selected + 1
                )

                st.session_state.result = None

                add_log(
                    f"MOVING TO TASK "
                    f"{current_selected + 2}"
                )

                st.rerun()

        else:

            st.balloons()

            st.markdown(
                f"""
                <div class="complete-box">

                <h1>🏆 NEXUS MISSION COMPLETE</h1>

                <h2>
                {st.session_state.difficulty}
                LEVEL MASTERED
                </h2>

                ALL {len(TASKS)} TASKS COMPLETED

                <br><br>

                FINAL AI SKILL SCORE:
                {average_score}

                </div>
                """,
                unsafe_allow_html=True
            )

    else:

        st.markdown(
            f"""
            <div class="fail-box">

            <h1>❌ TASK FAILED</h1>

            <h2>
            TASK MATCH SCORE:
            {result["score"]}%
            </h2>

            TEST CASES PASSED:

            <b>
            {result["passed"]}/{result["total"]}
            </b>

            <br><br>

            Your code does not solve the assigned task.

            <br><br>

            🧠 NEXUS DECISION:

            CURRENT TASK REMAINS ACTIVE.

            <br>

            🔒 NEXT TASK REMAINS LOCKED.

            </div>
            """,
            unsafe_allow_html=True
        )

        if result["error"]:

            st.error(
                result["error"]
            )

    st.subheader("🧪 TEST ANALYSIS")

    dataframe = pd.DataFrame(
        result["rows"]
    )

    st.dataframe(
        dataframe,
        use_container_width=True,
        hide_index=True
    )


# ============================================================
# DECISION STREAM + SKILLS
# ============================================================

st.divider()

terminal_column, skill_column = st.columns(
    [1, 1]
)


with terminal_column:

    st.subheader("⚡ AI DECISION STREAM")

    terminal_text = "<br>".join(
        st.session_state.logs[-15:]
    )

    st.markdown(
        f"""
        <div class="terminal">

        {terminal_text}

        <br><br>

        <span style="color:#22d3ee">

        █ NEXUS AI ACTIVE

        </span>

        </div>
        """,
        unsafe_allow_html=True
    )


with skill_column:

    st.subheader("📊 NEXUS SKILL INTELLIGENCE")

    skills = list(
        st.session_state.skills.keys()
    )

    values = list(
        st.session_state.skills.values()
    )

    skill_figure = go.Figure()

    skill_figure.add_trace(
        go.Bar(
            x=skills,
            y=values,
            text=values,
            textposition="auto"
        )
    )

    skill_figure.update_layout(
        height=350,
        yaxis_range=[0, 100],
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(
            color="white"
        )
    )

    st.plotly_chart(
        skill_figure,
        use_container_width=True
    )


# ============================================================
# PROGRESS GRAPH
# ============================================================

st.divider()

st.subheader("📈 NEXUS LEARNING EVOLUTION")

history = st.session_state.history

progress_figure = go.Figure()

progress_figure.add_trace(
    go.Scatter(
        x=[
            f"Stage {i}"
            for i in range(len(history))
        ],
        y=history,
        mode="lines+markers",
        fill="tozeroy"
    )
)

progress_figure.update_layout(
    height=350,
    yaxis_range=[0, 100],
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(
        color="white"
    )
)

st.plotly_chart(
    progress_figure,
    use_container_width=True
)


# ============================================================
# FOOTER
# ============================================================

st.divider()

st.caption(
    "NEXUS AI v4.0 | "
    "Autonomous Adaptive Coding Intelligence"
)