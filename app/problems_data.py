import random

# Real, high-quality sample problems
REAL_PROBLEMS = [
    {
        "id": "two_sum",
        "title": "Two Sum",
        "difficulty": "Easy",
        "tags": ["Array", "Hash Table"],
        "description": "Given an array of integers nums and an integer target, return indices of the two numbers such that they add up to target.",
        "content": {
            "title": "Two Sum",
            "problem": "Two Sum",
            "description": "Given an array of integers nums and an integer target, return indices of the two numbers such that they add up to target. You may assume that each input would have exactly one solution, and you may not use the same element twice.",
            "objectives": ["Find the two indices that sum to target", "Return them as a list [index1, index2]"],
            "constraints": ["2 <= nums.length <= 10^4", "-10^9 <= nums[i] <= 10^9", "-10^9 <= target <= 10^9", "Only one valid answer exists"],
            "test_cases": ["Input: nums = [2,7,11,15], target = 9 -> Output: [0,1]", "Input: nums = [3,2,4], target = 6 -> Output: [1,2]"],
            "pseudocode": "m = {}\nfor i,x in enumerate(nums):\n    t = target - x\n    if t in m:\n        return [m[t], i]\n    m[x] = i\nreturn []",
            "concepts_needed": ["Hash Map", "Iteration", "Indices"]
        }
    },
    {
        "id": "valid_parentheses",
        "title": "Valid Parentheses",
        "difficulty": "Easy",
        "tags": ["String", "Stack"],
        "description": "Given a string s containing just the characters '(', ')', '{', '}', '[' and ']', determine if the input string is valid.",
        "content": {
            "title": "Valid Parentheses",
            "problem": "Valid Parentheses",
            "description": "Given a string s containing just the characters '(', ')', '{', '}', '[' and ']', determine if the input string is valid. An input string is valid if: Open brackets must be closed by the same type of brackets. Open brackets must be closed in the correct order.",
            "objectives": ["Implement a stack-based solution", "Return True if valid, False otherwise"],
            "constraints": ["1 <= s.length <= 10^4", "s consists of parentheses only '()[]{}'"],
            "test_cases": ["Input: s = '()' -> Output: True", "Input: s = '()[]{}' -> Output: True", "Input: s = '(]' -> Output: False"],
            "pseudocode": "pairs = {')':'(', ']':'[', '}':'{'}\nst = []\nfor ch in s:\n    if ch in '([{':\n        st.append(ch)\n    else:\n        if not st or st.pop() != pairs[ch]:\n            return False\nreturn not st",
            "concepts_needed": ["Stack", "Mapping", "Iteration"]
        }
    },
    {
        "id": "lru_cache",
        "title": "LRU Cache",
        "difficulty": "Medium",
        "tags": ["Design", "Hash Table", "Linked List"],
        "description": "Design a data structure that follows the constraints of a Least Recently Used (LRU) cache.",
        "content": {
            "title": "LRU Cache",
            "problem": "LRU Cache",
            "description": "Design a data structure that follows the constraints of a Least Recently Used (LRU) cache. Implement the LRUCache class: LRUCache(int capacity) Initialize the LRU cache with positive size capacity. int get(int key) Return the value of the key if the key exists, otherwise return -1. void put(int key, int value) Update the value of the key if the key exists. Otherwise, add the key-value pair to the cache. If the number of keys exceeds the capacity from this operation, evict the least recently used key.",
            "objectives": ["Implement get and put in O(1) time complexity"],
            "constraints": ["1 <= capacity <= 3000", "0 <= key <= 10^4", "0 <= value <= 10^5", "At most 2 * 10^5 calls will be made to get and put"],
            "test_cases": ["LRUCache(2); put(1, 1); put(2, 2); get(1); put(3, 3); get(2); -> [null, null, null, 1, null, -1]"],
            "pseudocode": "class LRU:\n    def __init__(self,c):\n        self.c=c; self.m={}; self.dl=DL()\n    def get(self,k):\n        if k not in self.m: return -1\n        n=self.m[k]; self.dl.move_front(n); return n.val\n    def put(self,k,v):\n        if k in self.m:\n            n=self.m[k]; n.val=v; self.dl.move_front(n)\n        else:\n            n=self.dl.push_front(k,v); self.m[k]=n\n            if self.dl.size>self.c:\n                k2=self.dl.pop_back(); del self.m[k2]",
            "concepts_needed": ["Hash Map", "Doubly Linked List", "O(1) Operations"]
        }
    },
    {
        "id": "merge_intervals",
        "title": "Merge Intervals",
        "difficulty": "Medium",
        "tags": ["Array", "Sorting"],
        "description": "Given an array of intervals where intervals[i] = [starti, endi], merge all overlapping intervals.",
        "content": {
            "title": "Merge Intervals",
            "problem": "Merge Intervals",
            "description": "Given an array of intervals where intervals[i] = [starti, endi], merge all overlapping intervals, and return an array of the non-overlapping intervals that cover all the intervals in the input.",
            "objectives": ["Sort intervals by start time", "Merge overlapping intervals"],
            "constraints": ["1 <= intervals.length <= 10^4", "intervals[i].length == 2", "0 <= starti <= endi <= 10^4"],
            "test_cases": ["Input: [[1,3],[2,6],[8,10],[15,18]] -> Output: [[1,6],[8,10],[15,18]]"],
            "pseudocode": "intervals.sort(key=lambda x:x[0])\nres=[]\nfor s,e in intervals:\n    if not res or res[-1][1] < s:\n        res.append([s,e])\n    else:\n        res[-1][1]=max(res[-1][1], e)\nreturn res",
            "concepts_needed": ["Sorting", "Greedy", "Intervals"]
        }
    },
    {
        "id": "trapping_rain_water",
        "title": "Trapping Rain Water",
        "difficulty": "Google-Hard",
        "tags": ["Array", "Two Pointers", "Dynamic Programming"],
        "description": "Given n non-negative integers representing an elevation map where the width of each bar is 1, compute how much water it can trap after raining.",
        "content": {
            "title": "Trapping Rain Water",
            "problem": "Trapping Rain Water",
            "description": "Given n non-negative integers representing an elevation map where the width of each bar is 1, compute how much water it can trap after raining.",
            "objectives": ["Calculate total trapped water units", "Aim for O(n) time complexity"],
            "constraints": ["n == height.length", "1 <= n <= 2 * 10^4", "0 <= height[i] <= 10^5"],
            "test_cases": ["Input: height = [0,1,0,2,1,0,1,3,2,1,2,1] -> Output: 6"],
            "pseudocode": "l,r=0,len(h)-1\nlm=rm=0\nans=0\nwhile l<r:\n    if h[l]<=h[r]:\n        lm=max(lm,h[l]); ans+=lm-h[l]; l+=1\n    else:\n        rm=max(rm,h[r]); ans+=rm-h[r]; r-=1\nreturn ans",
            "concepts_needed": ["Two Pointers", "Prefix/Suffix Max"]
        }
    },
     {
        "id": "word_ladder",
        "title": "Word Ladder",
        "difficulty": "Google-Hard",
        "tags": ["Hash Table", "String", "BFS"],
        "description": "A transformation sequence from word beginWord to word endWord using a dictionary wordList is a sequence of words such that adjacent words differ by one letter.",
        "content": {
            "title": "Word Ladder",
            "problem": "Word Ladder",
            "description": "Given two words, beginWord and endWord, and a dictionary wordList, return the number of words in the shortest transformation sequence from beginWord to endWord, or 0 if no such sequence exists.",
            "objectives": ["Use Breadth-First Search (BFS)", "Find shortest path length"],
            "constraints": ["1 <= beginWord.length <= 10", "endWord.length == beginWord.length", "1 <= wordList.length <= 5000"],
            "test_cases": ["Input: beginWord = 'hit', endWord = 'cog', wordList = ['hot','dot','dog','lot','log','cog'] -> Output: 5"],
            "pseudocode": "from collections import deque\nq=deque([(beginWord,1)])\nseen={beginWord}\nwhile q:\n    w,d=q.popleft()\n    if w==endWord: return d\n    for nw in neighbors(w,wordList):\n        if nw not in seen:\n            seen.add(nw); q.append((nw,d+1))\nreturn 0",
            "concepts_needed": ["BFS", "Graph", "Visited Set"]
        }
    }
]

# Generate ~500 mock problems to simulate the "Pool"
MOCK_TAGS = ["Array", "DP", "Graph", "Tree", "String", "Greedy", "Backtracking", "Bit Manipulation"]
MOCK_DIFFICULTIES = ["Beginner", "Easy", "Medium", "Hard", "Google-Hard"]

def generate_mock_problems():
    pool = list(REAL_PROBLEMS)
    
    for i in range(1, 501):
        # Skip if we already have enough real ones, but we want 500 total
        if i <= len(REAL_PROBLEMS):
            continue
            
        diff = random.choice(MOCK_DIFFICULTIES)
        tag1 = random.choice(MOCK_TAGS)
        tag2 = random.choice(MOCK_TAGS)
        
        pool.append({
            "id": f"prob_{i}",
            "title": f"Problem {i}: {tag1} Optimization",
            "difficulty": diff,
            "tags": [tag1, tag2],
            "description": f"This is a placeholder for problem #{i}. It involves advanced concepts of {tag1} and {tag2}.",
            "content": {
                "title": f"Problem {i}: {tag1} Optimization",
                "problem": f"Problem {i}",
                "description": f"This is a placeholder description for Problem {i}. In a real scenario, this would contain a detailed problem statement involving {tag1} and {tag2}.",
                "objectives": [f"Solve using {tag1} principles", f"Optimize for {tag2}"],
                "constraints": ["Time Limit: 1s", "Memory Limit: 256MB"],
                "test_cases": ["Input: [1, 2, 3] -> Output: 6"]
            }
        })
    return pool

PROBLEM_POOL = generate_mock_problems()

def get_all_problems_metadata():
    """Returns the list for the dashboard (lightweight)"""
    return [
        {
            "id": p["id"],
            "title": p["title"],
            "difficulty": p["difficulty"],
            "tags": p["tags"],
            "description": p["description"]
        }
        for p in PROBLEM_POOL
    ]

def get_problem_content(problem_id):
    """Returns the full content for the workspace"""
    for p in PROBLEM_POOL:
        if p["id"] == problem_id:
            return p["content"]
    return None

# Concept-driven problem sets
def generate_concept_problems():
    def mk(id, title, diff, tags, desc, pseudocode, concepts, objectives, constraints, tests):
        return {
            "id": id,
            "title": title,
            "difficulty": diff,
            "tags": tags,
            "description": desc,
            "content": {
                "title": title,
                "problem": title,
                "description": desc,
                "objectives": objectives,
                "constraints": constraints,
                "test_cases": tests,
                "pseudocode": pseudocode,
                "concepts_needed": concepts
            }
        }
    data = {}
    data["Core Basics"] = [
        mk(
            "basics_echo_input",
            "Echo Input",
            "Beginner",
            ["Concepts", "IO"],
            "Write a program that reads a single line of text from the user and prints it back to the console. This is the 'Hello World' of interactive programs, verifying that you can capture standard input and write to standard output.",
            "s = input()\nprint(s)",
            ["input function", "print function"],
            ["Use input() to read a string", "Use print() to display the string"],
            ["Input is a single line of text"],
            ["Input: Hello -> Output: Hello"]
        ),
        mk(
            "basics_format_output",
            "Format Output",
            "Beginner",
            ["Concepts", "IO"],
            "Read a name (string) and an age (integer) from two separate lines. Print them in the format 'Name:Age' using Python's f-string formatting. This teaches you how to combine different data types into a single output string.",
            "name = input()\nage = int(input())\nprint(f\"{name}:{age}\")",
            ["f-strings", "int() casting"],
            ["Read name as string", "Read age and convert to int", "Print formatted string 'Name:Age'"],
            ["Age will be a valid integer"],
            ["Input: Alice\n25 -> Output: Alice:25"]
        ),
        mk(
            "basics_casting_sum",
            "Casting Sum",
            "Easy",
            ["Concepts", "Types"],
            "Read two integers from separate lines, add them together, and print the result. Since input() returns a string, you must explicitly convert (cast) the values to integers before adding them.",
            "a = int(input())\nb = int(input())\nprint(a + b)",
            ["int()", "Arithmetic Operators"],
            ["Read first number", "Read second number", "Convert both to integers", "Print their sum"],
            ["Inputs are valid integers"],
            ["Input: 5\n10 -> Output: 15"]
        ),
        mk(
            "basics_strip_whitespace",
            "Strip Whitespace",
            "Easy",
            ["Concepts", "String"],
            "Read a string that may have extra spaces at the beginning or end. Use the strip() method to remove these leading and trailing whitespaces, then print the cleaned string.",
            "s = input()\nprint(s.strip())",
            ["str.strip()", "String Methods"],
            ["Read input string", "Remove leading/trailing spaces", "Print result"],
            ["Input contains printable ASCII characters"],
            ["Input: '  hello  ' -> Output: 'hello'"]
        ),
        mk(
            "basics_validate_indentation",
            "Fix Indentation",
            "Medium",
            ["Concepts", "Syntax"],
            "Python relies on indentation. Read a line of code that uses a tab character ('\\t') for indentation and convert it to use 4 spaces instead. This mimics a common code formatter task.",
            "code = input()\nprint(code.replace('\\t', '    '))",
            ["str.replace()", "Escape Characters"],
            ["Read code line", "Replace all tabs with 4 spaces", "Print formatted code"],
            ["Input is a single line string"],
            ["Input: '\\tdef func():' -> Output: '    def func():'"]
        )
    ]
    data["Operators"] = [
        mk(
            "ops_eval_expr",
            "Evaluate Addition",
            "Easy",
            ["Concepts", "Operators"],
            "Read a string representing a simple addition expression (e.g., '10+20+5'). Your task is to split the string by the '+' character, convert each part into an integer, and calculate the total sum. This teaches parsing strings and applying arithmetic.",
            "expr = input()\nprint(sum(int(x) for x in expr.split('+')))",
            ["str.split()", "sum()", "List Comprehension"],
            ["Read input string", "Split by '+'", "Convert parts to int", "Print sum"],
            ["Input contains only numbers and '+'"],
            ["Input: '1+2+3' -> Output: 6"]
        ),
        mk(
            "ops_compare_pairs",
            "Compare Pairs",
            "Easy",
            ["Concepts", "Comparison"],
            "Read an integer N, followed by N lines each containing two space-separated integers. For each pair, check if they are equal. Print the total count of pairs where the two numbers are equal.",
            "n = int(input())\nc = 0\nfor _ in range(n):\n    a, b = map(int, input().split())\n    if a == b: c += 1\nprint(c)",
            ["Equality Operator (==)", "Looping"],
            ["Read N", "Loop N times", "Parse pair (a, b)", "Count if a == b", "Print final count"],
            ["N <= 10^5", "Numbers are integers"],
            ["Input: 3\n1 1\n2 3\n4 4 -> Output: 2"]
        ),
        mk(
            "ops_bitwise_mask",
            "Bitwise Masking",
            "Medium",
            ["Concepts", "Bitwise"],
            "Read an integer mask, then a list of space-separated integers. Apply the bitwise AND (&) operator between each number and the mask. Print the resulting list. This filters bits based on the mask.",
            "mask = int(input())\nnums = list(map(int, input().split()))\nprint([x & mask for x in nums])",
            ["Bitwise AND (&)", "List Comprehension"],
            ["Read mask", "Read list of numbers", "Apply (x & mask) to each", "Print result list"],
            ["All inputs are integers"],
            ["Input: 3\n1 2 3 4 -> Output: [1, 2, 3, 0] (Since 3 is 011 binary)"]
        ),
        mk(
            "ops_membership",
            "Set Membership",
            "Easy",
            ["Concepts", "Membership"],
            "Read a line of space-separated words to form a 'universe' set. Then read a second line of query words. For each query word, return True if it exists in the universe set, and False otherwise. Output the results as a list of Booleans.",
            "s = set(input().split())\nq = input().split()\nprint([x in s for x in q])",
            ["'in' operator", "set()", "List Comprehension"],
            ["Read universe words into a Set", "Read query words", "Check if each query word is 'in' the Set", "Print list of Booleans"],
            ["Words are case-sensitive"],
            ["Input: 'apple banana'\n'apple orange' -> Output: [True, False]"]
        ),
        mk(
            "ops_identity",
            "Identity vs Equality",
            "Medium",
            ["Concepts", "Identity"],
            "Demonstrate the difference between 'is' (identity) and '==' (equality). Create two separate lists with the same content (e.g., [1,2]). Print the result of 'a is b' (False, different objects) and 'a == b' (True, same content). Then make an alias 'c = a' and check 'a is c'.",
            "a = [1, 2]\nb = [1, 2]\nc = a\nprint(f'{a is b} {a == b} {a is c}')",
            ["'is' operator", "'==' operator", "Object Identity"],
            ["Create two identical but separate lists", "Compare with 'is' (expect False)", "Compare with '==' (expect True)", "Create alias and compare 'is' (expect True)"],
            ["None"],
            ["Output: False True True"]
        )
    ]
    data["Data Structures"] = [
        mk(
            "ds_list_ops",
            "List Operations",
            "Easy",
            ["Data Structures", "List"],
            "Read a list of space-separated integers. Append the number 10 to the end of the list, then remove (pop) the first element. Print the modified list.",
            "lst = list(map(int, input().split()))\nlst.append(10)\nlst.pop(0)\nprint(lst)",
            ["list.append()", "list.pop()"],
            ["Read list of integers", "Append 10", "Pop index 0", "Print list"],
            ["Input has at least one number"],
            ["Input: 1 2 -> Output: [2, 10]"]
        ),
        mk(
            "ds_tuple_unpack",
            "Tuple Unpacking",
            "Easy",
            ["Data Structures", "Tuple"],
            "Read a sequence of numbers, convert them into a tuple, and unpack the first two elements into variables 'a' and 'b'. Print 'a' and 'b'. This demonstrates how to extract values from a fixed-size sequence.",
            "t = tuple(map(int, input().split()))\na, b = t[:2]\nprint(a, b)",
            ["Tuple", "Unpacking"],
            ["Read numbers into tuple", "Unpack first two elements", "Print them separated by space"],
            ["Input has at least 2 numbers"],
            ["Input: 3 4 5 -> Output: 3 4"]
        ),
        mk(
            "ds_set_ops",
            "Set Operations",
            "Medium",
            ["Data Structures", "Set"],
            "Read two lines of space-separated words. Convert each line into a set. First, print the sorted list of their UNION (elements in either set). Second, print the sorted list of their INTERSECTION (elements in both sets).",
            "a = set(input().split())\nb = set(input().split())\nprint(sorted(list(a | b)))\nprint(sorted(list(a & b)))",
            ["Set Union (|)", "Set Intersection (&)", "sorted()"],
            ["Read set A", "Read set B", "Compute Union (A | B)", "Compute Intersection (A & B)", "Print sorted lists"],
            ["Words are case-sensitive"],
            ["Input: a b\nb c -> Output:\n['a', 'b', 'c']\n['b']"]
        ),
        mk(
            "ds_dict_count",
            "Word Frequency",
            "Easy",
            ["Data Structures", "Dict"],
            "Read a single line of words. Use a dictionary to count the frequency of each word. The keys should be the words, and the values should be their counts. Print the resulting dictionary.",
            "d = {}\nfor w in input().split():\n    d[w] = d.get(w, 0) + 1\nprint(d)",
            ["Dictionary", "dict.get()", "Looping"],
            ["Read words", "Loop through words", "Increment count in dict", "Print dict"],
            ["None"],
            ["Input: apple banana apple -> Output: {'apple': 2, 'banana': 1}"]
        ),
        mk(
            "ds_sort_slice",
            "Sort and Slice",
            "Medium",
            ["Data Structures", "List"],
            "Read a list of integers and an integer K. Sort the list in ascending order, then slice it to keep only the first K elements (the K smallest numbers). Print the sliced list.",
            "nums = list(map(int, input().split()))\nk = int(input())\nnums.sort()\nprint(nums[:k])",
            ["list.sort()", "List Slicing"],
            ["Read numbers", "Read K", "Sort numbers", "Slice [:k]", "Print result"],
            ["K <= list length"],
            ["Input: 3 1 2\n2 -> Output: [1, 2]"]
        )
    ]
    data["Control Flow"] = [
        mk(
            "cf_grade",
            "Grade Calculator",
            "Easy",
            ["Control Flow", "If-Else"],
            "Read an integer score (0-100). Assign a letter grade: 'A' if score >= 90, 'B' if score >= 80, else 'C'. Print the grade.",
            "s = int(input())\nprint('A' if s >= 90 else 'B' if s >= 80 else 'C')",
            ["if-elif-else", "Conditional Expression"],
            ["Read score", "Check if >= 90", "Check if >= 80", "Print Grade"],
            ["0 <= score <= 100"],
            ["Input: 85 -> Output: B"]
        ),
        mk(
            "cf_break_continue",
            "Loop Control",
            "Easy",
            ["Control Flow", "Loops"],
            "Read a sequence of integers. Sum them up, but adhere to these rules: 1) If a number is negative, skip it (continue). 2) If a number is 0, stop processing immediately (break). Print the final sum.",
            "ans = 0\nfor x in map(int, input().split()):\n    if x == 0: break\n    if x < 0: continue\n    ans += x\nprint(ans)",
            ["break", "continue", "for loop"],
            ["Loop through numbers", "If 0, break", "If < 0, continue", "Add to sum", "Print sum"],
            ["Input ends naturally or with 0"],
            ["Input: 1 -2 3 0 5 -> Output: 4 (1 + 3, stops at 0)"]
        ),
        mk(
            "cf_while_sum",
            "While Loop Sum",
            "Beginner",
            ["Control Flow", "While"],
            "Continuously read integers from standard input, one per line, until the input is '0'. Calculate and print the sum of all entered numbers (excluding the final 0).",
            "s = 0\nx = int(input())\nwhile x != 0:\n    s += x\n    x = int(input())\nprint(s)",
            ["while loop", "Accumulator"],
            ["Initialize sum = 0", "Read first number", "Loop while number != 0", "Add to sum", "Read next number", "Print total"],
            ["Input sequence always ends with 0"],
            ["Input: 5\n5\n0 -> Output: 10"]
        ),
        mk(
            "cf_comp_even",
            "Filter Evens",
            "Easy",
            ["Control Flow", "List Comprehension"],
            "Read a list of integers. Use a list comprehension to create a new list containing only the even numbers. Print the new list.",
            "nums = list(map(int, input().split()))\nprint([x for x in nums if x % 2 == 0])",
            ["List Comprehension", "Modulo Operator (%)"],
            ["Read numbers", "Filter x % 2 == 0", "Create new list", "Print it"],
            ["None"],
            ["Input: 1 2 3 4 -> Output: [2, 4]"]
        ),
        mk(
            "cf_gen_squares",
            "Generator Function",
            "Medium",
            ["Control Flow", "Generator"],
            "Define a generator function that yields the square of numbers from 0 up to N-1. Read N, call the generator, and print the results as a list.",
            "def gen(n):\n    for i in range(n):\n        yield i * i\nprint(list(gen(int(input()))))",
            ["yield", "Generator Function"],
            ["Define generator", "Yield i*i", "Read N", "Convert generator to list", "Print list"],
            ["N >= 0"],
            ["Input: 5 -> Output: [0, 1, 4, 9, 16]"]
        )
    ]
    data["Functions"] = [
        mk(
            "fn_args_defaults",
            "Default Arguments",
            "Easy",
            ["Functions", "Arguments"],
            "Define a function 'f' that takes two arguments, 'a' and 'b'. Give 'b' a default value of 1. The function should return the sum of 'a' and 'b'. Call the function with a single argument (e.g., 2) to demonstrate the default value usage, and print the result.",
            "def f(a, b=1):\n    return a + b\nprint(f(2))",
            ["Default Arguments", "def"],
            ["Define function with default", "Call with one arg", "Print result"],
            ["None"],
            ["Output: 3"]
        ),
        mk(
            "fn_kwargs",
            "Keyword Arguments",
            "Easy",
            ["Functions", "Kwargs"],
            "Define a function that calculates the area of a rectangle (width * height). Call this function using keyword arguments (e.g., h=2, w=3) in a different order than defined. Print the result.",
            "def area(w, h):\n    return w * h\nprint(area(h=2, w=3))",
            ["Keyword Arguments", "Function Call"],
            ["Define area function", "Call using name=value", "Print result"],
            ["None"],
            ["Output: 6"]
        ),
        mk(
            "fn_varargs",
            "Variable Arguments (*args)",
            "Medium",
            ["Functions", "*args"],
            "Define a function that accepts any number of positional arguments using *args. The function should return the sum of all arguments. Call it with 3 numbers and print the result.",
            "def s(*args):\n    return sum(args)\nprint(s(1, 2, 3))",
            ["*args", "sum()"],
            ["Define function with *args", "Sum the args tuple", "Call with multiple args", "Print result"],
            ["None"],
            ["Output: 6"]
        ),
        mk(
            "fn_dict_kwargs",
            "Dictionary Unpacking (**kwargs)",
            "Medium",
            ["Functions", "**kwargs"],
            "Define a function that takes 'a' and 'b' and returns their sum. Create a dictionary containing keys 'a' and 'b' with values. Use the double-asterisk operator (**) to unpack this dictionary as keyword arguments when calling the function. Print the result.",
            "def f(a, b):\n    return a + b\nd = {'a': 2, 'b': 5}\nprint(f(**d))",
            ["Dictionary Unpacking", "** operator"],
            ["Define function", "Create dictionary", "Call function with **d", "Print result"],
            ["Keys must match arg names"],
            ["Output: 7"]
        ),
        mk(
            "fn_decorator_time",
            "Simple Decorator",
            "Hard",
            ["Functions", "Decorators"],
            "Create a decorator that measures the execution time of a function. (For this simplified version, just print the result). Use a wrapper function inside the decorator. Apply it to a function that sums numbers up to N.",
            "import time\ndef deco(g):\n    def w(*a, **k):\n        t = time.time()\n        r = g(*a, **k)\n        print(int((time.time() - t) * 1000))\n        return r\n    return w\n@deco\ndef work(n):\n    s = 0\n    for i in range(n): s += i\n    return s\nprint(work(10000))",
            ["Decorator", "Wrapper Function", "time module"],
            ["Define decorator", "Define wrapper", "Apply @deco", "Call decorated function"],
            ["None"],
            ["Output: (Time in ms)\n(Sum result)"]
        )
    ]
    data["Modules & Packages"] = [
        mk("mod_import_alias","Import Alias","Beginner",["modules"],"Use alias.","import math as m\nprint(m.sqrt(9))",["import","alias"],["Alias usage"],["ints"],["Output:3"]),
        mk("mod_custom_module","Custom Module","Medium",["modules"],"Import local module.","import mymod\nprint(mymod.run())",["import","module"],["Create mymod.py"],["file present"],["Depends on file"]),
        mk("mod_json_parse","JSON Parse","Easy",["stdlib","json"],"Parse JSON.","import json\ns='{\"a\":1}'\nprint(json.loads(s)['a'])",["json"],["Deserialize"],["valid json"],["Output:1"]),
        mk("mod_datetime_format","Datetime Format","Easy",["stdlib","datetime"],"Format date.","from datetime import datetime\nprint(datetime(2020,1,1).strftime('%Y-%m-%d'))",["datetime","strftime"],["Formatting"],["date"],["Output:'2020-01-01'"]),
        mk("mod_random_sample","Random Sample","Easy",["stdlib","random"],"Pick sample.","import random\nprint(random.sample([1,2,3,4],2))",["random","sample"],["Select items"],["list"],["Size 2"])
    ]
    data["OOP"] = [
        mk(
            "oop_class_init",
            "Class Initialization",
            "Beginner",
            ["OOP", "Classes"],
            "Define a class named 'A' with an '__init__' method that initializes an instance variable 'x'. Create an instance of 'A' with the value 5, and print the value of 'x'. This teaches the basics of object creation and state.",
            "class A:\n    def __init__(self, x):\n        self.x = x\nprint(A(5).x)",
            ["class", "__init__", "Instance Variable"],
            ["Define class A", "Define __init__", "Set self.x", "Instantiate and print x"],
            ["None"],
            ["Output: 5"]
        ),
        mk(
            "oop_classmethod",
            "Class Method",
            "Medium",
            ["OOP", "Decorators"],
            "Define a class 'C' with a class method named 'make' (using the @classmethod decorator). This method should return a new instance of the class (cls()). Call this factory method and check if the result is an instance of 'C'.",
            "class C:\n    @classmethod\n    def make(cls):\n        return cls()\nprint(isinstance(C.make(), C))",
            ["@classmethod", "Factory Pattern"],
            ["Define class", "Define @classmethod", "Return cls()", "Verify instance"],
            ["None"],
            ["Output: True"]
        ),
        mk(
            "oop_staticmethod",
            "Static Method",
            "Medium",
            ["OOP", "Decorators"],
            "Define a class 'M' with a static method 'add' (using @staticmethod). It should take two numbers and return their sum. Call 'M.add(2, 3)' without creating an instance of 'M'.",
            "class M:\n    @staticmethod\n    def add(a, b):\n        return a + b\nprint(M.add(2, 3))",
            ["@staticmethod", "Utility Method"],
            ["Define class", "Define @staticmethod", "Add args", "Call via Class.method"],
            ["None"],
            ["Output: 5"]
        ),
        mk(
            "oop_inheritance",
            "Inheritance",
            "Medium",
            ["OOP", "Inheritance"],
            "Define a base class 'B' with a method 'f' returning 'B'. Then define a subclass 'D' that inherits from 'B' and overrides 'f' to return 'D'. Create an instance of 'D' and print the result of calling 'f()'.",
            "class B:\n    def f(self): return 'B'\nclass D(B):\n    def f(self): return 'D'\nprint(D().f())",
            ["Inheritance", "Method Overriding"],
            ["Define base class", "Define subclass(Base)", "Override method", "Call method on subclass"],
            ["None"],
            ["Output: 'D'"]
        ),
        mk(
            "oop_dunder_str",
            "String Representation (__str__)",
            "Medium",
            ["OOP", "Magic Methods"],
            "Define a class 'P' that stores a value 'n'. Implement the '__str__' magic method to return the string representation of 'n'. Create an instance P(7) and print it (which implicitly calls __str__).",
            "class P:\n    def __init__(self, n): self.n = n\n    def __str__(self): return f'{self.n}'\nprint(str(P(7)))",
            ["__str__", "String Conversion"],
            ["Define class", "Implement __str__", "Return string", "Print instance"],
            ["None"],
            ["Output: '7'"]
        )
    ]
    data["Error & Exception Handling"] = [
        mk("ex_try_except","Try Except","Beginner",["exceptions"],"Handle ValueError.","try:\n    x=int(input())\n    print(x)\nexcept ValueError:\n    print('error')",["try","except"],["Catch exception"],["input"],["Non-int -> 'error'"]),
        mk("ex_raise","Raise","Easy",["exceptions"],"Raise custom error.","def f(x):\n    if x<0: raise RuntimeError('neg')\n    return x\nprint(f(1))",["raise"],["Custom raise"],["int"],["Negative raises"]),
        mk("ex_else_finally","Else Finally","Medium",["exceptions"],"Use else/finally.","try:\n    print('work')\nexcept Exception:\n    print('err')\nelse:\n    print('ok')\nfinally:\n    print('done')",["else","finally"],["Flow"],["stdout"],["Always prints done"]),
        mk("ex_custom_exception","Custom Exception","Medium",["exceptions"],"Define custom exception.","class E(Exception): pass\nraise E('bad')",["class","Exception"],["Custom type"],["error"],["Raises E"]),
        mk("ex_context_manager","Context Manager Error","Hard",["exceptions","with"],"Ensure file closed.","try:\n    with open('f.txt') as f:\n        print(len(f.read()))\nexcept FileNotFoundError:\n    print('missing')",["with","FileNotFoundError"],["Safe open"],["file"],["Missing->'missing'"])
    ]
    data["File Handling"] = [
        mk("fh_write_read","Write and Read","Easy",["file"],"Write then read file.","with open('t.txt','w') as f: f.write('hi')\nwith open('t.txt') as f: print(f.read())",["open","with"],["Text io"],["fs"],["Output:'hi'"]),
        mk("fh_binary_len","Binary Length","Medium",["file"],"Read binary length.","with open('b.bin','rb') as f:\n    print(len(f.read()))",["rb","len"],["Binary io"],["fs"],["Outputs size"]),
        mk("fh_append","Append Lines","Easy",["file"],"Append line.","with open('t.txt','a') as f: f.write('\\nX')",["append"],["Add text"],["fs"],["File updated"]),
        mk("fh_csv","CSV Parse","Medium",["file","csv"],"Parse CSV into list.","import csv\nwith open('d.csv') as f:\n    r=csv.reader(f)\n    print(list(r))",["csv"],["Parse rows"],["file"],["Rows printed"]),
        mk("fh_json","JSON Write","Medium",["file","json"],"Write JSON.","import json\nwith open('o.json','w') as f:\n    json.dump({'a':1}, f)",["json","dump"],["Serialize"],["fs"],["File created"])
    ]
    data["Iterators & Generators"] = [
        mk("it_next","Next Iterator","Beginner",["iterators"],"Use iter and next.","it=iter([1,2])\nprint(next(it), next(it))",["iter","next"],["Iterator use"],["list"],["Output:'1 2'"]),
        mk("it_custom","Custom Iterator","Medium",["iterators"],"Implement __iter__ and __next__.","class R:\n    def __init__(self,n): self.n=n; self.i=0\n    def __iter__(self): return self\n    def __next__(self):\n        if self.i>=self.n: raise StopIteration\n        v=self.i; self.i+=1; return v\nprint(list(R(3)))",["__iter__","__next__"],["Iterable"],["n"],["Output:[0,1,2]"]),
        mk("gen_yield_range","Yield Range","Easy",["generators"],"Yield numbers.","def g(n):\n    for i in range(n): yield i\nprint(list(g(4)))",["yield"],["Generator"],["n"],["Output:[0,1,2,3]"]),
        mk("gen_expr","Generator Expression","Easy",["generators"],"Use gen expression.","n=int(input())\nprint(sum(i*i for i in range(n)))",["gen expr"],["Lazy sum"],["n"],["Input:3 -> 5"]),
        mk("gen_lazy_file","Lazy File Read","Medium",["generators","file"],"Yield lines lazily.","def lines(p):\n    with open(p) as f:\n        for ln in f: yield ln.strip()\nprint(list(lines('t.txt')))",["yield","with"],["Lazy IO"],["file"],["Lines list"])
    ]
    data["Decorators & Closures"] = [
        mk("deco_logger","Logger Decorator","Medium",["decorators"],"Log calls.","def deco(f):\n    def w(*a,**k):\n        print(f.__name__); return f(*a,**k)\n    return w\n@deco\ndef add(a,b): return a+b\nprint(add(2,3))",["decorator","closure"],["Wrap func"],["ints"],["Output: 'add' then 5"]),
        mk("closure_counter","Closure Counter","Easy",["closures"],"Persistent counter.","def make():\n    c=0\n    def inc():\n        nonlocal c; c+=1; return c\n    return inc\nf=make(); print(f(), f())",["nonlocal","closure"],["Stateful func"],["calls"],["Output:'1 2'"]),
        mk("class_decorator","Class Decorator","Hard",["decorators"],"Decorate class to add attr.","def deco(cls):\n    cls.mark=True; return cls\n@deco\nclass A: pass\nprint(A.mark)",["class deco"],["Modify class"],["class"],["Output:True"]),
        mk("deco_cache","Cache Decorator","Medium",["decorators"],"Simple memoization.","def memo(f):\n    c={}\n    def w(x):\n        if x in c: return c[x]\n        r=f(x); c[x]=r; return r\n    return w\n@memo\ndef fib(n):\n    return n if n<2 else fib(n-1)+fib(n-2)\nprint(fib(10))",["cache","dict"],["Memoize"],["n<=30"],["Output:55"]),
        mk("deco_retry","Retry Decorator","Hard",["decorators"],"Retry on exception.","def retry(f):\n    def w(*a,**k):\n        for _ in range(3):\n            try: return f(*a,**k)\n            except Exception: pass\n        raise RuntimeError('fail')\n    return w\n@retry\ndef flaky(): raise ValueError\ntry:\n    flaky()\nexcept RuntimeError: print('fail')",["retry","exceptions"],["Handle errors"],["raise"],["Output:'fail'"])
    ]
    data["Python Memory Model"] = [
        mk("mem_shallow_copy","Shallow Copy","Easy",["memory"],"Demonstrate shallow copy.","import copy\nx=[[1],[2]]\ny=copy.copy(x)\ny[0].append(9)\nprint(x)",["copy","mutability"],["Shallow effect"],["lists"],["Output:'[[1,9],[2]]'"]),
        mk("mem_deep_copy","Deep Copy","Easy",["memory"],"Demonstrate deep copy.","import copy\nx=[[1],[2]]\ny=copy.deepcopy(x)\ny[0].append(9)\nprint(x)",["deepcopy"],["Isolated"],["lists"],["Output:'[[1],[2]]'"]),
        mk("mem_ref_count","Reference Count","Medium",["memory"],"Reference increments.","import sys\nx=[]\nprint(sys.getrefcount(x))",["refcount"],["Observe count"],["sys"],["Integer printed"]),
        mk("mem_mutability","Mutability Demo","Beginner",["memory"],"Mutable vs immutable.","a=[1,2]\nb=a\nb.append(3)\nprint(a)",["list","mutability"],["Alias change"],["list"],["Output:'[1,2,3]'"]),
        mk("mem_interning","String Interning","Medium",["memory"],"Compare identities.","a='abc'\nb='abc'\nprint(a is b, a==b)",["is","=="],["Interning"],["string"],["Often True True"])
    ]
    data["Multithreading & Multiprocessing"] = [
        mk("mt_thread_sum","Thread Sum","Hard",["threading"],"Sum with threads.","import threading\nnums=list(range(1000))\ns=0\nlock=threading.Lock()\ndef work(arr):\n    global s\n    t=sum(arr)\n    with lock: s+=t\nts=[]\nfor i in range(4):\n    t=threading.Thread(target=work,args=(nums[i*250:(i+1)*250],))\n    ts.append(t); t.start()\nfor t in ts: t.join()\nprint(s)",["threading","lock"],["Concurrency"],["cpu"],["Output total"]),
        mk("mp_process_sum","Process Sum","Hard",["multiprocessing"],"Sum with processes.","from multiprocessing import Pool\nnums=list(range(1000))\nwith Pool(4) as p:\n    print(sum(p.map(sum,[nums[i*250:(i+1)*250] for i in range(4)])))",["multiprocessing","Pool"],["Parallel"],["cpu"],["Output total"]),
        mk("mt_queue","Thread Queue","Medium",["threading"],"Use queue.","import queue, threading\nq=queue.Queue()\nfor i in range(5): q.put(i)\nres=[]\ndef w():\n    while not q.empty(): res.append(q.get())\nt=threading.Thread(target=w); t.start(); t.join()\nprint(res)",["Queue","threading"],["Producer-consumer"],["threads"],["Collected list"]),
        mk("mp_pipe","Process Pipe","Hard",["multiprocessing"],"Pipe communication.","from multiprocessing import Process, Pipe\nparent,child=Pipe()\ndef w(c): c.send('ok')\np=Process(target=w,args=(child,))\np.start(); print(parent.recv()); p.join()",["Pipe","Process"],["IPC"],["cpu"],["Output:'ok'"]),
        mk("mt_vs_mp","Threads vs Processes","Medium",["concurrency"],"Demonstrate GIL effect.","import threading, time\nx=0\ndef w():\n    global x\n    for _ in range(10**6): x+=1\ns=time.time();\nts=[threading.Thread(target=w) for _ in range(2)]\n[t.start() for t in ts]; [t.join() for t in ts]\nprint(int(time.time()-s))",["GIL"],["Contention"],["cpu"],["Seconds printed"])
    ]
    data["Async Programming (asyncio)"] = [
        mk("as_fetch","Async Fetch","Hard",["asyncio"],"Concurrent sleeps.","import asyncio\nasync def f(n):\n    await asyncio.sleep(n); return n\nasync def main():\n    r=await asyncio.gather(f(1),f(2))\n    print(r)\nasyncio.run(main())",["async","await"],["Gather tasks"],["event loop"],["Output:[1,2]"]),
        mk("as_semaphore","Semaphore","Hard",["asyncio"],"Limit concurrency.","import asyncio\nsemaphore=asyncio.Semaphore(2)\nasync def f(i):\n    async with semaphore:\n        await asyncio.sleep(0.1)\n        return i\nasync def main():\n    print(await asyncio.gather(*[f(i) for i in range(5)]))\nasyncio.run(main())",["Semaphore"],["Limit tasks"],["loop"],["Returns list"]),
        mk("as_timeout","Timeout","Medium",["asyncio"],"Timeout a task.","import asyncio\nasync def f(): await asyncio.sleep(2)\nasync def main():\n    try:\n        await asyncio.wait_for(f(),1)\n    except asyncio.TimeoutError:\n        print('timeout')\nasyncio.run(main())",["wait_for"],["Timeout"],["loop"],["Output:'timeout'"]),
        mk("as_task_cancel","Task Cancel","Medium",["asyncio"],"Cancel task.","import asyncio\nasync def f():\n    try:\n        await asyncio.sleep(10)\n    except asyncio.CancelledError:\n        print('cancelled')\nasync def main():\n    t=asyncio.create_task(f())\n    await asyncio.sleep(0.1)\n    t.cancel(); await asyncio.sleep(0.1)\nasyncio.run(main())",["CancelledError"],["Cancel"],["loop"],["Output:'cancelled'"]),
        mk("as_queue","Async Queue","Hard",["asyncio"],"Producer/consumer.","import asyncio\nasync def main():\n    q=asyncio.Queue()\n    async def prod():\n        for i in range(3): await q.put(i)\n    async def cons():\n        out=[]\n        for _ in range(3): out.append(await q.get())\n        print(out)\n    await asyncio.gather(prod(),cons())\nasyncio.run(main())",["Queue"],["Async queue"],["loop"],["Output:[0,1,2]"])
    ]
    data["Networking"] = [
        mk("net_requests_get","HTTP GET","Easy",["network","requests"],"GET a URL.","import requests\nprint(requests.get('https://httpbin.org/get').status_code)",["requests.get"],["HTTP"],["internet"],["Output:200"]),
        mk("net_socket_echo","Socket Echo","Hard",["network","socket"],"Echo client/server.","import socket\ns=socket.socket(); s.bind(('127.0.0.1',0)); s.listen(1)\nport=s.getsockname()[1]\nprint(port)",["socket"],["Bind/listen"],["local"],["Prints port"]),
        mk("net_json_api","JSON API","Medium",["network","json"],"Parse JSON API.","import requests\nprint(requests.get('https://httpbin.org/json').json()['slideshow']['title'])",["json"],["Parse JSON"],["internet"],["Title printed"]),
        mk("net_params","URL Params","Easy",["network","requests"],"Send params.","import requests\nprint(requests.get('https://httpbin.org/get',params={'a':1}).json()['args']['a'])",["params"],["Query string"],["net"],["Output:'1'"]),
        mk("net_post","POST","Medium",["network","requests"],"POST JSON.","import requests\nprint(requests.post('https://httpbin.org/post',json={'x':1}).status_code)",["post","json"],["HTTP POST"],["net"],["Output:200"])
    ]
    data["Data Serialization"] = [
        mk("ser_json","JSON Serialize","Easy",["json"],"Serialize dict.","import json\nprint(json.dumps({'a':1}))",["json.dumps"],["Serialize"],["dict"],["Output string"]),
        mk("ser_pickle","Pickle Serialize","Medium",["pickle"],"Serialize object.","import pickle\nprint(len(pickle.dumps({'a':[1,2]})))",["pickle"],["Binary"],["obj"],["Length printed"]),
        mk("ser_yaml","YAML Load","Medium",["yaml"],"Load YAML.","import yaml\nprint(yaml.safe_load('a: 1')['a'])",["yaml"],["Parse"],["string"],["Output:1"]),
        mk("ser_csv","CSV Write","Easy",["csv"],"Write CSV.","import csv\nwith open('o.csv','w',newline='') as f:\n    w=csv.writer(f); w.writerow(['a','b'])",["csv.writer"],["Write row"],["file"],["File created"]),
        mk("ser_bytes","Bytes Encode","Easy",["bytes"],"Encode string to bytes.","print('hi'.encode('utf-8'))",["bytes","encode"],["Encoding"],["utf-8"],["Output: b'hi'"])
    ]
    data["Advanced Concepts"] = [
        mk("adv_context_manager","Context Manager","Medium",["with"],"Implement context manager.","class CM:\n    def __enter__(self): print('enter'); return self\n    def __exit__(self, a,b,c): print('exit')\nwith CM(): pass",["__enter__","__exit__"],["Resource mgmt"],["class"],["Prints enter/exit"]),
        mk("adv_abc","Abstract Base Class","Medium",["abc"],"Use ABC.","from abc import ABC, abstractmethod\nclass A(ABC):\n    @abstractmethod\n    def f(self): pass\nclass B(A):\n    def f(self): return 1\nprint(B().f())",["abc","abstractmethod"],["Contract"],["class"],["Output:1"]),
        mk("adv_metaclass","Metaclass","Hard",["metaclass"],"Add attr via metaclass.","class M(type):\n    def __new__(m,n,b):\n        b['mark']=True; return super().__new__(m,n,b)\nclass C(metaclass=M): pass\nprint(C.mark)",["type","__new__"],["Meta"],["class"],["Output:True"]),
        mk("adv_reflection","Reflection","Easy",["reflection"],"Use getattr/setattr.","class A: pass\nsetattr(A,'x',10)\nprint(getattr(A,'x'))",["getattr","setattr"],["Reflect"],["class"],["Output:10"]),
        mk("adv_descriptor","Descriptor","Hard",["descriptor"],"Create descriptor.","class D:\n    def __get__(self, obj, typ): return 1\nclass C:\n    x=D()\nprint(C().x)",["descriptor"],["Access control"],["class"],["Output:1"])
    ]
    data["Testing"] = [
        mk("test_unittest","unittest Basics","Medium",["testing"],"Write unittest.", "import unittest\nclass T(unittest.TestCase):\n    def test_add(self): self.assertEqual(1+1,2)\nunittest.main()",["unittest","assert"],["Write test"],["runner"],["Passes"]),
        mk("test_pytest","pytest Assert","Medium",["testing"],"Simple pytest test.", "def test_add():\n    assert 1+1==2",["pytest","assert"],["Write test"],["runner"],["Passes"]),
        mk("test_mock","Mocking","Hard",["testing","mock"],"Mock function.","from unittest.mock import patch\nimport time\nwith patch('time.time', return_value=0):\n    print(time.time())",["mock"],["Replace call"],["patch"],["Output:0"]),
        mk("test_param","Parametrize","Medium",["testing"],"Param case list.","cases=[(1,2,3),(2,3,5)]\nprint(all(a+b==c for a,b,c in cases))",["cases"],["Multiple cases"],["list"],["Output:True"]),
        mk("test_fixture","Fixture Pattern","Easy",["testing"],"Use setup-like fixture.", "def setup(): return [1,2,3]\narr=setup()\nprint(sum(arr))",["setup"],["Init data"],["call"],["Output:6"])
    ]
    data["Performance"] = [
        mk("perf_timeit","timeit","Easy",["perf"],"Measure function time.","import timeit\nprint(timeit.timeit('sum(range(1000))', number=100))",["timeit"],["Benchmark"],["cpu"],["Float printed"]),
        mk("perf_lru_cache","LRU Cache Decorator","Medium",["perf"],"Cache calls.","from functools import lru_cache\n@lru_cache(None)\ndef f(n): return n if n<2 else f(n-1)+f(n-2)\nprint(f(30))",["lru_cache"],["Memoize"],["n"],["Output fib"]),
        mk("perf_profile","Profile cProfile","Hard",["perf"],"Profile function.","import cProfile\ncProfile.run('sum(range(100000))')",["cProfile"],["Profile"],["cpu"],["Profiler output"]),
        mk("perf_big_o","Big-O Demo","Beginner",["perf"],"O(n) vs O(n^2).","n=int(input())\nprint(sum(range(n)))\nprint(sum(i*j for i in range(n) for j in range(n)))",["loops"],["Growth"],["n small"],["Two numbers"]),
        mk("perf_numpy","NumPy Vectorize","Medium",["numpy"],"Vector sum.", "import numpy as np\narr=np.array([1,2,3])\nprint(arr+arr)",["numpy"],["Vector"],["np"],["Output:[2,4,6]"])
    ]
    data["Common Frameworks/Libraries"] = [
        mk("fw_fastapi","FastAPI Hello","Medium",["fastapi"],"Minimal FastAPI app.","from fastapi import FastAPI\napp=FastAPI()\n@app.get('/')\ndef read_root(): return {'hello':'world'}",["fastapi"],["Route"],["server"],["Returns JSON"]),
        mk("fw_flask","Flask Hello","Medium",["flask"],"Minimal Flask app.","from flask import Flask\napp=Flask(__name__)\n@app.route('/')\ndef hi(): return 'hi'",["flask"],["Route"],["server"],["Returns text"]),
        mk("fw_numpy","NumPy Sum","Beginner",["numpy"],"Sum array.", "import numpy as np\nprint(np.sum([1,2,3]))",["numpy"],["Sum"],["np"],["Output:6"]),
        mk("fw_pandas","Pandas Series","Beginner",["pandas"],"Create Series.", "import pandas as pd\nprint(pd.Series([1,2,3]).tolist())",["pandas"],["Series"],["pd"],["Output:[1,2,3]"]),
        mk("fw_tensorflow","TensorFlow Const","Hard",["tensorflow"],"Create constant.","import tensorflow as tf\nprint(tf.constant(1))",["tensorflow"],["Tensor"],["tf"],["Output tensor"])
    ]

    # Expand each category to 50 problems using variations
    for cat, problems in data.items():
        base_count = len(problems)
        target_count = 50
        
        for i in range(base_count + 1, target_count + 1):
            # Pick a random base problem to vary
            base = random.choice(problems[:base_count])
            
            new_id = f"{base['id']}_var_{i}"
            new_title = f"{base['title']} - Variation {i}"
            
            # Simple variation logic for placeholder
            new_desc = f"{base['description']} (Practice Variation #{i}). Try implementing this with a slightly different approach or optimized logic."
            
            problems.append(mk(
                new_id,
                new_title,
                base["difficulty"],
                base["tags"],
                new_desc,
                base["content"]["pseudocode"], # Re-use pseudocode for now
                base["content"]["concepts_needed"],
                base["content"]["objectives"],
                base["content"]["constraints"],
                base["content"]["test_cases"]
            ))

    return data
CONCEPT_PROBLEMS = generate_concept_problems()

# Technique-driven problem sets
def generate_technique_problems():
    def mk(id, title, diff, tags, desc, pseudocode, concepts, objectives, constraints, tests):
        return {
            "id": id,
            "title": title,
            "difficulty": diff,
            "tags": tags,
            "description": desc,
            "content": {
                "title": title,
                "problem": title,
                "description": desc,
                "objectives": objectives,
                "constraints": constraints,
                "test_cases": tests,
                "pseudocode": pseudocode,
                "concepts_needed": concepts
            }
        }

    data = {}
    
    # 1. Pattern-Based
    data["Two Pointers"] = [
        mk(
            "tp_two_sum_sorted",
            "Two Sum II - Input Array Is Sorted",
            "Medium",
            ["Techniques", "Two Pointers"],
            "Given a 1-indexed array of integers 'numbers' that is already sorted in non-decreasing order, find two numbers such that they add up to a specific 'target' number. Return the indices of the two numbers (1-indexed) as an integer array [index1, index2].\n\nExample:\nInput: numbers = [2,7,11,15], target = 9\nOutput: [1,2]\nExplanation: The sum of 2 and 7 is 9. Therefore, index1 = 1, index2 = 2.",
            "l, r = 0, len(nums)-1\nwhile l < r:\n    s = nums[l] + nums[r]\n    if s == target: return [l+1, r+1]\n    if s < target: l += 1\n    else: r -= 1\nreturn [-1,-1]",
            ["Two Pointers", "Array"],
            ["Use left and right pointers", "Move pointers based on sum comparison", "Return 1-based indices"],
            ["Array is sorted ascending", "Exactly one solution exists"],
            ["Input: [2,7,11,15], 9 -> Output: [1,2]"]
        ),
        mk(
            "tp_valid_palindrome",
            "Valid Palindrome",
            "Easy",
            ["Techniques", "Two Pointers"],
            "A phrase is a palindrome if, after converting all uppercase letters into lowercase letters and removing all non-alphanumeric characters, it reads the same forward and backward. Given a string 's', return True if it is a palindrome, or False otherwise.\n\nExample:\nInput: s = \"A man, a plan, a canal: Panama\"\nOutput: True\nExplanation: \"amanaplanacanalpanama\" is a palindrome.",
            "l, r = 0, len(s) - 1\nwhile l < r:\n    while l < r and not s[l].isalnum(): l += 1\n    while l < r and not s[r].isalnum(): r -= 1\n    if s[l].lower() != s[r].lower(): return False\n    l += 1; r -= 1\nreturn True",
            ["Two Pointers", "String"],
            ["Ignore non-alphanumeric characters", "Compare characters from both ends", "Case insensitive comparison"],
            ["s consists of printable ASCII characters"],
            ["Input: \"race a car\" -> Output: False"]
        ),
        mk(
            "tp_container_most_water",
            "Container With Most Water",
            "Medium",
            ["Techniques", "Two Pointers"],
            "You are given an integer array 'height' of length n. There are n vertical lines drawn such that the two endpoints of the ith line are (i, 0) and (i, height[i]). Find two lines that together with the x-axis form a container, such that the container contains the most water. Return the maximum amount of water a container can store.\n\nExample:\nInput: height = [1,8,6,2,5,4,8,3,7]\nOutput: 49\nExplanation: The max area is between index 1 (height 8) and index 8 (height 7). Width is 7, min height is 7. Area = 7 * 7 = 49.",
            "l, r = 0, len(height) - 1\nmax_area = 0\nwhile l < r:\n    w = r - l\n    h = min(height[l], height[r])\n    max_area = max(max_area, w * h)\n    if height[l] < height[r]:\n        l += 1\n    else:\n        r -= 1\nreturn max_area",
            ["Two Pointers", "Greedy"],
            ["Maximize area = width * min(height)", "Move the pointer with smaller height"],
            ["n >= 2", "height[i] >= 0"],
            ["Input: [1,1] -> Output: 1"]
        )
    ]
    data["Sliding Window"] = [
        mk(
            "sw_max_sum_k",
            "Maximum Sum Subarray of Size K",
            "Easy",
            ["Techniques", "Sliding Window"],
            "Given an array of integers and a number K, find the maximum sum of a subarray of size K.\n\nExample:\nInput: nums = [2,1,5,1,3,2], K = 3\nOutput: 9\nExplanation: Subarray with maximum sum is [5,1,3].",
            "window = sum(nums[:K])\nans = window\nfor i in range(K, len(nums)):\n    window += nums[i] - nums[i-K]\n    ans = max(ans, window)\nreturn ans",
            ["Sliding Window", "Fixed Size Window"],
            ["Calculate initial window sum", "Slide window one step at a time", "Update max sum"],
            ["1 <= K <= nums.length"],
            ["Input: [2,3,4,1,5], K=2 -> Output: 7"]
        ),
        mk(
            "sw_longest_unique",
            "Longest Substring Without Repeating Characters",
            "Medium",
            ["Techniques", "Sliding Window"],
            "Given a string 's', find the length of the longest substring without repeating characters.\n\nExample:\nInput: s = \"abcabcbb\"\nOutput: 3\nExplanation: The answer is \"abc\", with the length of 3.",
            "seen = {}\nstart = 0\nbest = 0\nfor i, ch in enumerate(s):\n    if ch in seen and seen[ch] >= start:\n        start = seen[ch] + 1\n    seen[ch] = i\n    best = max(best, i - start + 1)\nreturn best",
            ["Sliding Window", "Dynamic Size Window", "Hash Map"],
            ["Expand window by adding char", "Shrink window if duplicate found", "Track max length"],
            ["s consists of English letters, digits, symbols and spaces"],
            ["Input: \"bbbbb\" -> Output: 1"]
        ),
        mk(
            "sw_min_sub_len",
            "Minimum Size Subarray Sum",
            "Medium",
            ["Techniques", "Sliding Window"],
            "Given an array of positive integers 'nums' and a positive integer 'target', return the minimal length of a subarray whose sum is greater than or equal to 'target'. If there is no such subarray, return 0.\n\nExample:\nInput: target = 7, nums = [2,3,1,2,4,3]\nOutput: 2\nExplanation: The subarray [4,3] has the minimal length under the problem constraint.",
            "l = 0\ntotal = 0\nres = float('inf')\nfor r in range(len(nums)):\n    total += nums[r]\n    while total >= target:\n        res = min(res, r - l + 1)\n        total -= nums[l]\n        l += 1\nreturn 0 if res == float('inf') else res",
            ["Sliding Window", "Dynamic Size Window"],
            ["Expand window until sum >= target", "Shrink window to minimize length"],
            ["nums[i] >= 1"],
            ["Input: 4, [1,4,4] -> Output: 1"]
        )
    ]
    data["Prefix Sum"] = [
        mk(
            "ps_range_sum",
            "Range Sum Query - Immutable",
            "Easy",
            ["Techniques", "Prefix Sum"],
            "Given an integer array 'nums', calculate the sum of the elements of 'nums' between indices 'left' and 'right' inclusive where left <= right.\nImplement the NumArray class:\n- NumArray(int[] nums) Initializes the object with the integer array nums.\n- int sumRange(int left, int right) Returns the sum of the elements of nums between indices left and right inclusive.\n\nExample:\nInput: nums = [-2, 0, 3, -5, 2, -1]\nsumRange(0, 2) -> 1\nsumRange(2, 5) -> -1\nsumRange(0, 5) -> -3",
            "class NumArray:\n    def __init__(self, nums):\n        self.P = [0]\n        for x in nums: self.P.append(self.P[-1] + x)\n    def sumRange(self, i, j):\n        return self.P[j+1] - self.P[i]",
            ["Prefix Sum", "Array Preprocessing"],
            ["Compute prefix sum array P", "Sum(i, j) = P[j+1] - P[i]"],
            ["Multiple queries will be made"],
            ["Input: See description"]
        )
    ]
    data["Binary Search"] = [
        mk(
            "bs_search_insert",
            "Search Insert Position",
            "Easy",
            ["Techniques", "Binary Search"],
            "Given a sorted array of distinct integers and a target value, return the index if the target is found. If not, return the index where it would be if it were inserted in order.\nYou must write an algorithm with O(log n) runtime complexity.\n\nExample:\nInput: nums = [1,3,5,6], target = 5\nOutput: 2\nInput: nums = [1,3,5,6], target = 2\nOutput: 1",
            "l, r = 0, len(nums)\nwhile l < r:\n    m = (l+r)//2\n    if nums[m] < target: l = m+1\n    else: r = m\nreturn l",
            ["Binary Search", "Lower Bound"],
            ["Find first index >= target"],
            ["nums is sorted ascending", "nums contains distinct values"],
            ["Input: [1,3,5,6], 7 -> Output: 4"]
        ),
        mk(
            "bs_first_last",
            "Find First and Last Position of Element in Sorted Array",
            "Medium",
            ["Techniques", "Binary Search"],
            "Given an array of integers 'nums' sorted in non-decreasing order, find the starting and ending position of a given 'target' value. If target is not found in the array, return [-1, -1].\n\nExample:\nInput: nums = [5,7,7,8,8,10], target = 8\nOutput: [3,4]",
            "from bisect import bisect_left, bisect_right\nl = bisect_left(nums, target)\nif l == len(nums) or nums[l] != target: return [-1, -1]\nr = bisect_right(nums, target) - 1\nreturn [l, r]",
            ["Binary Search", "Bisect"],
            ["Find first occurrence", "Find last occurrence"],
            ["O(log n) time complexity"],
            ["Input: [], 0 -> Output: [-1,-1]"]
        )
    ]

    # 2. Data Structures
    data["Hash Maps"] = [
        mk(
            "hm_group_anagrams",
            "Group Anagrams",
            "Medium",
            ["Techniques", "Hash Map", "String"],
            "Given an array of strings 'strs', group the anagrams together. You can return the answer in any order. An Anagram is a word or phrase formed by rearranging the letters of a different word or phrase, typically using all the original letters exactly once.\n\nExample:\nInput: strs = [\"eat\",\"tea\",\"tan\",\"ate\",\"nat\",\"bat\"]\nOutput: [[\"bat\"],[\"nat\",\"tan\"],[\"ate\",\"eat\",\"tea\"]]",
            "from collections import defaultdict\nans = defaultdict(list)\nfor s in strs:\n    ans[tuple(sorted(s))].append(s)\nreturn ans.values()",
            ["Hash Map", "Sorting", "Tuple Keys"],
            ["Sort string to use as key", "Group by sorted key"],
            ["strs[i].length <= 100"],
            ["Input: [\"a\"] -> Output: [[\"a\"]]"]
        ),
        mk(
            "hm_two_sum",
            "Two Sum",
            "Easy",
            ["Techniques", "Hash Map"],
            "Given an array of integers 'nums' and an integer 'target', return indices of the two numbers such that they add up to 'target'. You may assume that each input would have exactly one solution, and you may not use the same element twice.\n\nExample:\nInput: nums = [2,7,11,15], target = 9\nOutput: [0,1]",
            "seen = {}\nfor i, num in enumerate(nums):\n    complement = target - num\n    if complement in seen:\n        return [seen[complement], i]\n    seen[num] = i",
            ["Hash Map", "One Pass"],
            ["Check if complement exists in map", "Store index of current number"],
            ["Exactly one valid answer exists"],
            ["Input: [3,2,4], 6 -> Output: [1,2]"]
        )
    ]
    data["Sets"] = [
        mk(
            "set_longest_consecutive",
            "Longest Consecutive Sequence",
            "Medium",
            ["Techniques", "Set", "Array"],
            "Given an unsorted array of integers 'nums', return the length of the longest consecutive elements sequence. You must write an algorithm that runs in O(n) time.\n\nExample:\nInput: nums = [100,4,200,1,3,2]\nOutput: 4\nExplanation: The longest consecutive elements sequence is [1, 2, 3, 4]. Therefore its length is 4.",
            "num_set = set(nums)\nlongest = 0\nfor num in num_set:\n    if num - 1 not in num_set:\n        current = num\n        streak = 1\n        while current + 1 in num_set:\n            current += 1\n            streak += 1\n        longest = max(longest, streak)\nreturn longest",
            ["Set", "O(n)"],
            ["Convert array to set for O(1) lookup", "Find sequence start (num-1 not in set)", "Count streak length"],
            ["0 <= nums.length <= 10^5"],
            ["Input: [0,3,7,2,5,8,4,6,0,1] -> Output: 9"]
        ),
        mk(
            "set_intersection",
            "Intersection of Two Arrays",
            "Easy",
            ["Techniques", "Set"],
            "Given two integer arrays 'nums1' and 'nums2', return an array of their intersection. Each element in the result must be unique and you may return the result in any order.\n\nExample:\nInput: nums1 = [1,2,2,1], nums2 = [2,2]\nOutput: [2]",
            "return list(set(nums1) & set(nums2))",
            ["Set", "Intersection"],
            ["Convert both arrays to sets", "Find intersection"],
            ["Result must be unique"],
            ["Input: [4,9,5], [9,4,9,8,4] -> Output: [9,4]"]
        )
    ]
    data["Stacks"] = [
        mk(
            "stk_valid_parens",
            "Valid Parentheses",
            "Easy",
            ["Techniques", "Stack"],
            "Given a string 's' containing just the characters '(', ')', '{', '}', '[' and ']', determine if the input string is valid. An input string is valid if: Open brackets must be closed by the same type of brackets. Open brackets must be closed in the correct order.\n\nExample:\nInput: s = \"()[]{}\"\nOutput: True",
            "stack = []\nmap = {')':'(', '}':'{', ']':'['}\nfor char in s:\n    if char in map:\n        if not stack or stack.pop() != map[char]:\n            return False\n    else:\n        stack.append(char)\nreturn not stack",
            ["Stack", "Dictionary"],
            ["Push opening brackets to stack", "Check closing brackets against top of stack"],
            ["s only contains ()[]{}"],
            ["Input: \"([)]\" -> Output: False"]
        ),
        mk(
            "stk_min_stack",
            "Min Stack",
            "Medium",
            ["Techniques", "Stack"],
            "Design a stack that supports push, pop, top, and retrieving the minimum element in constant time.\nImplement the MinStack class:\n- void push(int val) pushes the element val onto the stack.\n- void pop() removes the element on the top of the stack.\n- int top() gets the top element of the stack.\n- int getMin() retrieves the minimum element in the stack.\n\nExample:\nMinStack minStack = new MinStack();\nminStack.push(-2);\nminStack.push(0);\nminStack.push(-3);\nminStack.getMin(); // return -3",
            "class MinStack:\n    def __init__(self):\n        self.stack = []\n        self.min_stack = []\n    def push(self, val):\n        self.stack.append(val)\n        if not self.min_stack or val <= self.min_stack[-1]:\n            self.min_stack.append(val)\n    def pop(self):\n        if self.stack.pop() == self.min_stack[-1]:\n            self.min_stack.pop()\n    def top(self): return self.stack[-1]\n    def getMin(self): return self.min_stack[-1]",
            ["Stack", "Design"],
            ["Use auxiliary stack to track minimums"],
            ["Methods must run in O(1) time"],
            ["Input: See description"]
        )
    ]
    data["Queues & Deques"] = [
        mk(
            "q_sliding_window_max",
            "Sliding Window Maximum",
            "Hard",
            ["Techniques", "Deque", "Sliding Window"],
            "You are given an array of integers 'nums', there is a sliding window of size 'k' which is moving from the very left of the array to the very right. You can only see the 'k' numbers in the window. Each time the sliding window moves right by one position. Return the max sliding window.\n\nExample:\nInput: nums = [1,3,-1,-3,5,3,6,7], k = 3\nOutput: [3,3,5,5,6,7]",
            "from collections import deque\nq = deque()\nres = []\nfor i, n in enumerate(nums):\n    while q and nums[q[-1]] < n:\n        q.pop()\n    q.append(i)\n    if q[0] == i - k:\n        q.popleft()\n    if i >= k - 1:\n        res.append(nums[q[0]])\nreturn res",
            ["Deque", "Monotonic Queue"],
            ["Maintain indices of decreasing elements in deque", "Remove out of window indices"],
            ["1 <= k <= nums.length"],
            ["Input: [1], 1 -> Output: [1]"]
        )
    ]
    data["Heaps"] = [
        mk(
            "heap_kth_largest",
            "Kth Largest Element in an Array",
            "Medium",
            ["Techniques", "Heap"],
            "Given an integer array 'nums' and an integer 'k', return the kth largest element in the array. Note that it is the kth largest element in the sorted order, not the kth distinct element.\n\nExample:\nInput: nums = [3,2,1,5,6,4], k = 2\nOutput: 5",
            "import heapq\nreturn heapq.nlargest(k, nums)[-1]",
            ["Heap", "Priority Queue"],
            ["Use min-heap of size k to track largest elements", "Or use nlargest helper"],
            ["1 <= k <= nums.length"],
            ["Input: [3,2,3,1,2,4,5,5,6], 4 -> Output: 4"]
        )
    ]
    data["Trees"] = [
        mk(
            "tree_invert",
            "Invert Binary Tree",
            "Easy",
            ["Techniques", "Tree", "Recursion"],
            "Given the root of a binary tree, invert the tree, and return its root.\n\nExample:\nInput: root = [4,2,7,1,3,6,9]\nOutput: [4,7,2,9,6,3,1]",
            "if not root: return None\nroot.left, root.right = self.invertTree(root.right), self.invertTree(root.left)\nreturn root",
            ["Recursion", "Tree"],
            ["Swap left and right children", "Recursively invert subtrees"],
            ["Number of nodes in the range [0, 100]"],
            ["Input: [2,1,3] -> Output: [2,3,1]"]
        ),
        mk(
            "tree_max_depth",
            "Maximum Depth of Binary Tree",
            "Easy",
            ["Techniques", "Tree", "DFS"],
            "Given the root of a binary tree, return its maximum depth. A binary tree's maximum depth is the number of nodes along the longest path from the root node down to the farthest leaf node.\n\nExample:\nInput: root = [3,9,20,null,null,15,7]\nOutput: 3",
            "if not root: return 0\nreturn 1 + max(self.maxDepth(root.left), self.maxDepth(root.right))",
            ["DFS", "Recursion"],
            ["Base case: null node has depth 0", "Recursive step: 1 + max(left, right)"],
            ["Range [0, 10^4] nodes"],
            ["Input: [1,null,2] -> Output: 2"]
        )
    ]
    data["Graphs"] = [
        mk(
            "bfs_shortest_path_grid",
            "Shortest Path in Binary Matrix",
            "Medium",
            ["Techniques", "BFS", "Grid"],
            "Given an n x n binary matrix 'grid', return the length of the shortest clear path in the matrix. If there is no clear path, return -1. A clear path in a binary matrix is a path from the top-left cell (0, 0) to the bottom-right cell (n - 1, n - 1) such that: All the visited cells of the path are 0. All the adjacent cells of the path are 8-directionally connected.\n\nExample:\nInput: grid = [[0,1],[1,0]]\nOutput: 2",
            "from collections import deque\nif grid[0][0] or grid[-1][-1]: return -1\nN = len(grid)\nq = deque([(0, 0, 1)])\ngrid[0][0] = 1\nwhile q:\n    r, c, d = q.popleft()\n    if (r, c) == (N-1, N-1): return d\n    for nr, nc in neighbors(r, c):\n        if 0 <= nr < N and 0 <= nc < N and not grid[nr][nc]:\n            grid[nr][nc] = 1\n            q.append((nr, nc, d+1))\nreturn -1",
            ["BFS", "Shortest Path"],
            ["Use Queue for BFS", "Mark visited to avoid cycles", "Explore 8 directions"],
            ["n x n grid"],
            ["Input: [[0,0,0],[1,1,0],[1,1,0]] -> Output: 4"]
        ),
        mk(
            "dfs_number_of_islands",
            "Number of Islands",
            "Medium",
            ["Techniques", "DFS", "Union Find"],
            "Given an m x n 2D binary grid 'grid' which represents a map of '1's (land) and '0's (water), return the number of islands. An island is surrounded by water and is formed by connecting adjacent lands horizontally or vertically.\n\nExample:\nInput: grid = [\n  [\"1\",\"1\",\"1\",\"1\",\"0\"],\n  [\"1\",\"1\",\"0\",\"1\",\"0\"],\n  [\"1\",\"1\",\"0\",\"0\",\"0\"],\n  [\"0\",\"0\",\"0\",\"0\",\"0\"]\n]\nOutput: 1",
            "def dfs(r, c):\n    if r<0 or c<0 or r>=len(grid) or c>=len(grid[0]) or grid[r][c] == '0': return\n    grid[r][c] = '0'\n    dfs(r+1, c); dfs(r-1, c); dfs(r, c+1); dfs(r, c-1)\ncount = 0\nfor r in range(len(grid)):\n    for c in range(len(grid[0])):\n        if grid[r][c] == '1':\n            dfs(r, c)\n            count += 1\nreturn count",
            ["DFS", "Flood Fill"],
            ["Iterate through grid", "Trigger DFS on unvisited land", "Mark visited land as water"],
            ["m x n grid"],
            ["Input: [['1','0'],['0','1']] -> Output: 2"]
        )
    ]

    # 3. Algorithmic
    data["Greedy"] = [
        mk(
            "greedy_jump_game",
            "Jump Game",
            "Medium",
            ["Techniques", "Greedy"],
            "You are given an integer array 'nums'. You are initially positioned at the array's first index, and each element in the array represents your maximum jump length at that position. Return true if you can reach the last index, or false otherwise.\n\nExample:\nInput: nums = [2,3,1,1,4]\nOutput: True\nExplanation: Jump 1 step from index 0 to 1, then 3 steps to the last index.",
            "m = 0\nfor i, n in enumerate(nums):\n    if i > m: return False\n    m = max(m, i + n)\nreturn True",
            ["Greedy", "Array"],
            ["Track maximum reachable index"],
            ["1 <= nums.length <= 10^4"],
            ["Input: [3,2,1,0,4] -> Output: False"]
        ),
        mk(
            "greedy_max_subarray",
            "Maximum Subarray",
            "Easy",
            ["Techniques", "Greedy", "Kadane's"],
            "Given an integer array 'nums', find the subarray with the largest sum, and return its sum.\n\nExample:\nInput: nums = [-2,1,-3,4,-1,2,1,-5,4]\nOutput: 6\nExplanation: The subarray [4,-1,2,1] has the largest sum 6.",
            "max_so_far = nums[0]\nmax_ending_here = nums[0]\nfor i in range(1, len(nums)):\n    max_ending_here = max(nums[i], max_ending_here + nums[i])\n    max_so_far = max(max_so_far, max_ending_here)\nreturn max_so_far",
            ["Greedy", "Kadane's Algorithm"],
            ["Iterate keeping track of current sum vs restarting"],
            ["1 <= nums.length <= 10^5"],
            ["Input: [1] -> Output: 1"]
        )
    ]
    data["Dynamic Programming"] = [
        mk(
            "dp_climbing_stairs",
            "Climbing Stairs",
            "Easy",
            ["Techniques", "DP"],
            "You are climbing a staircase. It takes 'n' steps to reach the top. Each time you can either climb 1 or 2 steps. In how many distinct ways can you climb to the top?\n\nExample:\nInput: n = 2\nOutput: 2\nExplanation: 1. 1 step + 1 step\n2. 2 steps",
            "if n <= 2: return n\na, b = 1, 2\nfor _ in range(3, n + 1):\n    a, b = b, a + b\nreturn b",
            ["DP", "Fibonacci"],
            ["Base cases: dp[1]=1, dp[2]=2", "Recurrence: dp[i] = dp[i-1] + dp[i-2]"],
            ["1 <= n <= 45"],
            ["Input: 3 -> Output: 3"]
        ),
        mk(
            "dp_coin_change",
            "Coin Change",
            "Medium",
            ["Techniques", "DP"],
            "You are given an integer array 'coins' representing coins of different denominations and an integer 'amount' representing a total amount of money. Return the fewest number of coins that you need to make up that amount. If that amount of money cannot be made up by any combination of the coins, return -1.\n\nExample:\nInput: coins = [1,2,5], amount = 11\nOutput: 3\nExplanation: 11 = 5 + 5 + 1",
            "dp = [float('inf')] * (amount + 1)\ndp[0] = 0\nfor a in range(1, amount + 1):\n    for c in coins:\n        if a - c >= 0:\n            dp[a] = min(dp[a], 1 + dp[a-c])\nreturn dp[amount] if dp[amount] != float('inf') else -1",
            ["DP", "Bottom-Up"],
            ["Initialize dp array with inf", "Iterate through amounts and coins"],
            ["0 <= amount <= 10^4"],
            ["Input: [2], 3 -> Output: -1"]
        )
    ]
    data["Recursion"] = [
        mk(
            "rec_fib",
            "Fibonacci Number",
            "Easy",
            ["Techniques", "Recursion"],
            "The Fibonacci numbers, commonly denoted F(n) form a sequence, called the Fibonacci sequence, such that each number is the sum of the two preceding ones, starting from 0 and 1. That is, F(0) = 0, F(1) = 1, F(n) = F(n - 1) + F(n - 2), for n > 1. Given 'n', calculate F(n).\n\nExample:\nInput: n = 2\nOutput: 1\nExplanation: F(2) = F(1) + F(0) = 1 + 0 = 1.",
            "if n <= 1: return n\nreturn self.fib(n-1) + self.fib(n-2)",
            ["Recursion"],
            ["Base case: n=0 return 0, n=1 return 1", "Recursive step: fib(n-1) + fib(n-2)"],
            ["0 <= n <= 30"],
            ["Input: 3 -> Output: 2"]
        )
    ]
    data["Divide & Conquer"] = [
        mk(
            "dc_majority_element",
            "Majority Element",
            "Easy",
            ["Techniques", "Divide & Conquer"],
            "Given an array 'nums' of size n, return the majority element. The majority element is the element that appears more than floor(n / 2) times. You may assume that the majority element always exists in the array.\n\nExample:\nInput: nums = [3,2,3]\nOutput: 3",
            "count = 0\ncandidate = None\nfor num in nums:\n    if count == 0:\n        candidate = num\n    count += (1 if num == candidate else -1)\nreturn candidate",
            ["Boyer-Moore Voting"],
            ["Find candidate in one pass", "Verify count (optional if guaranteed)"],
            ["Non-empty array"],
            ["Input: [2,2,1,1,1,2,2] -> Output: 2"]
        )
    ]
    data["Backtracking"] = [
        mk(
            "bt_permutations",
            "Permutations",
            "Medium",
            ["Techniques", "Backtracking"],
            "Given an array 'nums' of distinct integers, return all the possible permutations. You can return the answer in any order.\n\nExample:\nInput: nums = [1,2,3]\nOutput: [[1,2,3],[1,3,2],[2,1,3],[2,3,1],[3,1,2],[3,2,1]]",
            "res = []\ndef backtrack(path, options):\n    if not options:\n        res.append(path)\n        return\n    for i in range(len(options)):\n        backtrack(path+[options[i]], options[:i]+options[i+1:])\nbacktrack([], nums)\nreturn res",
            ["Backtracking", "Recursion"],
            ["Explore all choices at each step", "Base case: no options left"],
            ["1 <= nums.length <= 6"],
            ["Input: [0,1] -> Output: [[0,1],[1,0]]"]
        ),
        mk(
            "bt_subsets",
            "Subsets",
            "Medium",
            ["Techniques", "Backtracking"],
            "Given an integer array 'nums' of unique elements, return all possible subsets (the power set). The solution set must not contain duplicate subsets. Return the solution in any order.\n\nExample:\nInput: nums = [1,2,3]\nOutput: [[],[1],[2],[1,2],[3],[1,3],[2,3],[1,2,3]]",
            "res = []\ndef backtrack(start, path):\n    res.append(path)\n    for i in range(start, len(nums)):\n        backtrack(i + 1, path + [nums[i]])\nbacktrack(0, [])\nreturn res",
            ["Backtracking", "Power Set"],
            ["Include or exclude current element", "Recursively generate subsets"],
            ["1 <= nums.length <= 10"],
            ["Input: [0] -> Output: [[],[0]]"]
        )
    ]

    # 4. Mathematical
    data["Math & Number Theory"] = []
    data["Combinatorics"] = []
    data["Probability & Geometry"] = []

    # 5. String Techniques
    data["Pattern Matching"] = []
    data["Tokenization & Parsing"] = []
    data["Tries"] = []

    # 6. Python-Specific
    data["List Comprehensions"] = []
    data["Built-in Functions"] = []
    data["Itertools & Collections"] = []
    data["Context Managers"] = []

    # 7. Optimisation
    data["Time & Space Optimisation"] = []
    data["Caching & Vectorization"] = []

    # 8. Problem Decomposition
    data["Modularisation & Abstraction"] = []
    data["Edge-Case Handling"] = []

    # 9. Input/Output
    data["Fast IO & Parsing"] = []

    # 10. Real-World
    data["Automation & Scripts"] = []
    data["Network & Concurrency"] = []
    data["Data Analysis"] = []

    # Fill each category to 50 problems
    for category in data:
        current_count = len(data[category])
        if current_count < 50:
            for i in range(current_count + 1, 51):
                c_slug = category.lower().replace(" ", "_").replace("&", "").replace("/", "_").replace("__", "_")
                pid = f"{c_slug}_tech_mock_{i}"
                title = f"{category} Technique {i}"
                diff = MOCK_DIFFICULTIES[i % len(MOCK_DIFFICULTIES)]
                tags = ["Techniques", category, MOCK_TAGS[i % len(MOCK_TAGS)]]
                desc = f"Master the {category} technique with problem #{i}. Focus on pattern recognition."
                
                prob = mk(
                    pid,
                    title,
                    diff,
                    tags,
                    desc,
                    f"# Implement {category} technique here\n# Problem {i}\n# Identify the pattern: {category}\n\ndef solve():\n    pass",
                    [category, "Pattern Recognition"],
                    [f"Apply {category}"],
                    ["Standard Python 3"],
                    [f"Input: Test {i} -> Output: Valid"]
                )
                data[category].append(prob)

    return data

TECHNIQUE_PROBLEMS = generate_technique_problems()

def get_concept_groups_metadata():
    out = []
    for group, items in CONCEPT_PROBLEMS.items():
        out.append({
            "group": group,
            "problems": [
                {
                    "id": it["id"],
                    "title": it["title"],
                    "difficulty": it["difficulty"],
                    "tags": it["tags"],
                    "description": it["description"]
                } for it in items
            ]
        })
    return out

def get_technique_groups_metadata():
    out = []
    for group, items in TECHNIQUE_PROBLEMS.items():
        out.append({
            "group": group,
            "problems": [
                {
                    "id": it["id"],
                    "title": it["title"],
                    "difficulty": it["difficulty"],
                    "tags": it["tags"],
                    "description": it["description"]
                } for it in items
            ]
        })
    return out

def get_group_problem_content(problem_id):
    for items in CONCEPT_PROBLEMS.values():
        for it in items:
            if it["id"] == problem_id:
                return it["content"]
    for items in TECHNIQUE_PROBLEMS.values():
        for it in items:
            if it["id"] == problem_id:
                return it["content"]
    return None
