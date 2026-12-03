"""24 small Python-function tasks. Each has a reference solution (`ref`) used only to
validate the tests/verifier, and hidden tests (args, expected). JSON-typed values only."""

T = []
def task(id, entry, spec, ref, tests):
    T.append(dict(id=id, entry=entry, spec=spec, ref=ref, tests=tests))

task("rev_words", "rev_words", "Reverse the order of words in a sentence. Words are separated by single spaces.",
 "def rev_words(s):\n    return ' '.join(s.split(' ')[::-1])",
 [(["a b c"], "c b a"), (["hello"], "hello"), (["one two"], "two one"), ([""], "")])
task("is_palin", "is_palin", "Return True if s is a palindrome ignoring case and ignoring all non-alphanumeric characters.",
 "def is_palin(s):\n    t=[c.lower() for c in s if c.isalnum()]\n    return t==t[::-1]",
 [(["A man, a plan, a canal: Panama"], True), (["abc"], False), ([""], True), (["No 'x' in Nixon"], True), (["ab"], False)])
task("second_largest", "second_largest", "Return the second largest DISTINCT value in a list of ints, or None if there are fewer than 2 distinct values.",
 "def second_largest(a):\n    s=sorted(set(a))\n    return s[-2] if len(s)>1 else None",
 [([[1,2,3]], 2), ([[5,5,5]], None), ([[3,1,3,2]], 2), ([[]], None), ([[-1,-5]], -5)])
task("run_length", "run_length", "Run-length encode a string: 'aaabcc' -> 'a3b1c2'. Empty string gives ''.",
 "def run_length(s):\n    o=[];i=0\n    while i<len(s):\n        j=i\n        while j<len(s) and s[j]==s[i]: j+=1\n        o.append(s[i]+str(j-i)); i=j\n    return ''.join(o)",
 [(["aaabcc"], "a3b1c2"), ([""], ""), (["z"], "z1"), (["aabbaa"], "a2b2a2"), (["aaaaaaaaaaaa"], "a12")])
task("fizz", "fizz", "Given int n, return a list of strings for 1..n: 'FizzBuzz' if divisible by 15, 'Fizz' if by 3, 'Buzz' if by 5, else the number as a string.",
 "def fizz(n):\n    return ['FizzBuzz' if i%15==0 else 'Fizz' if i%3==0 else 'Buzz' if i%5==0 else str(i) for i in range(1,n+1)]",
 [([5], ["1","2","Fizz","4","Buzz"]), ([0], []), ([15], ["1","2","Fizz","4","Buzz","Fizz","7","8","Fizz","Buzz","11","Fizz","13","14","FizzBuzz"])])
task("flatten", "flatten", "Flatten an arbitrarily nested list of ints into a single flat list, preserving order.",
 "def flatten(a):\n    o=[]\n    for x in a:\n        if isinstance(x,list): o+=flatten(x)\n        else: o.append(x)\n    return o",
 [([[1,[2,[3,[4]]],5]], [1,2,3,4,5]), ([[]], []), ([[[],[[]]]], []), ([[1,2]], [1,2]), ([[[[7]]]], [7])])
task("balanced", "balanced", "Return True if the brackets ()[]{} in the string are balanced and properly nested; ignore other characters.",
 "def balanced(s):\n    st=[];p={')':'(',']':'[','}':'{'}\n    for c in s:\n        if c in '([{': st.append(c)\n        elif c in p:\n            if not st or st.pop()!=p[c]: return False\n    return not st",
 [(["([]{})"], True), (["(]"], False), (["((("], False), ([""], True), (["a(b)c]"], False), (["{[()]}"], True)])
task("two_sum", "two_sum", "Return the pair of indices [i, j] with i<j such that a[i]+a[j]==target, choosing the smallest i then smallest j. Return None if there is none.",
 "def two_sum(a,t):\n    for i in range(len(a)):\n        for j in range(i+1,len(a)):\n            if a[i]+a[j]==t: return [i,j]\n    return None",
 [([[2,7,11,15],9], [0,1]), ([[1,2,3],7], None), ([[3,3],6], [0,1]), ([[1,4,2,3],5], [0,1]), ([[],0], None)])
task("roman", "roman", "Convert a positive int (1..3999) to a Roman numeral string.",
 "def roman(n):\n    v=[(1000,'M'),(900,'CM'),(500,'D'),(400,'CD'),(100,'C'),(90,'XC'),(50,'L'),(40,'XL'),(10,'X'),(9,'IX'),(5,'V'),(4,'IV'),(1,'I')]\n    o=''\n    for a,b in v:\n        while n>=a: o+=b; n-=a\n    return o",
 [([4], "IV"), ([9], "IX"), ([1994], "MCMXCIV"), ([3999], "MMMCMXCIX"), ([58], "LVIII")])
task("anagram_groups", "anagram_groups", "Group a list of words into anagram groups. Return a list of groups; each group is sorted alphabetically, and the list of groups is sorted by the first word of each group.",
 "def anagram_groups(w):\n    d={}\n    for x in w: d.setdefault(''.join(sorted(x)),[]).append(x)\n    return sorted(sorted(g) for g in d.values())",
 [([["eat","tea","tan","ate","nat","bat"]], [["ate","eat","tea"],["bat"],["nat","tan"]]), ([[]], []), ([["a"]], [["a"]])])
task("merge_intervals", "merge_intervals", "Merge overlapping intervals (intervals that touch, e.g. [1,2] and [2,3], also merge). Input is a list of [start,end] in any order; return merged list sorted by start.",
 "def merge_intervals(a):\n    o=[]\n    for s,e in sorted(a):\n        if o and s<=o[-1][1]: o[-1][1]=max(o[-1][1],e)\n        else: o.append([s,e])\n    return o",
 [([[[1,3],[2,6],[8,10],[15,18]]], [[1,6],[8,10],[15,18]]), ([[[1,2],[2,3]]], [[1,3]]), ([[]], []), ([[[5,6],[1,10]]], [[1,10]]), ([[[1,4],[0,0]]], [[0,0],[1,4]])])
task("longest_common_prefix", "longest_common_prefix", "Return the longest common prefix of a list of strings ('' if none or if the list is empty).",
 "def longest_common_prefix(a):\n    if not a: return ''\n    p=a[0]\n    for s in a:\n        while not s.startswith(p): p=p[:-1]\n    return p",
 [([["flower","flow","flight"]], "fl"), ([["dog","car"]], ""), ([[]], ""), ([["a"]], "a"), ([["abc","abc"]], "abc")])
task("count_vowels", "count_vowels", "Count the vowels (a, e, i, o, u, case-insensitive) in a string.",
 "def count_vowels(s):\n    return sum(c in 'aeiou' for c in s.lower())",
 [(["Hello World"], 3), ([""], 0), (["AEIOU"], 5), (["xyz"], 0), (["Queueing"], 5)])
task("pascal_row", "pascal_row", "Return row n (0-indexed) of Pascal's triangle as a list of ints.",
 "def pascal_row(n):\n    r=[1]\n    for _ in range(n): r=[a+b for a,b in zip([0]+r,r+[0])]\n    return r",
 [([0], [1]), ([1], [1,1]), ([4], [1,4,6,4,1]), ([6], [1,6,15,20,15,6,1])])
task("rotate", "rotate", "Rotate a list to the right by k steps (k may be larger than the length or 0). Return a new list.",
 "def rotate(a,k):\n    if not a: return []\n    k%=len(a)\n    return a[-k:]+a[:-k] if k else a[:]",
 [([[1,2,3,4,5],2], [4,5,1,2,3]), ([[1,2],5], [2,1]), ([[],3], []), ([[1,2,3],0], [1,2,3]), ([[1,2,3],3], [1,2,3])])
task("word_freq_top", "word_freq_top", "Return the most frequent word in a text (lowercase, words split on whitespace). Ties are broken alphabetically (smallest first). Return '' for empty text.",
 "def word_freq_top(t):\n    d={}\n    for w in t.lower().split(): d[w]=d.get(w,0)+1\n    return min(d,key=lambda w:(-d[w],w)) if d else ''",
 [(["the cat the dog"], "the"), (["b a b a"], "a"), ([""], ""), (["Go go GO stop"], "go"), (["x"], "x")])
task("to_binary", "to_binary", "Convert a non-negative int to its binary string without a '0b' prefix ('0' for 0). Do not use bin() or format().",
 "def to_binary(n):\n    if n==0: return '0'\n    o=''\n    while n: o=str(n%2)+o; n//=2\n    return o",
 [([0], "0"), ([5], "101"), ([255], "11111111"), ([1], "1"), ([1024], "10000000000")])
task("valid_ipv4", "valid_ipv4", "Return True if s is a valid IPv4 address: exactly four dot-separated decimal numbers 0..255, no leading zeros (except '0' itself), digits only.",
 "def valid_ipv4(s):\n    p=s.split('.')\n    if len(p)!=4: return False\n    for x in p:\n        if not x.isdigit() or not x.isascii() or (len(x)>1 and x[0]=='0') or int(x)>255: return False\n    return True",
 [(["192.168.1.1"], True), (["256.1.1.1"], False), (["1.1.1"], False), (["01.1.1.1"], False), (["0.0.0.0"], True), (["1.1.1.a"], False), (["1.2.3.4.5"], False)])
task("max_subarray", "max_subarray", "Return the maximum sum of a non-empty contiguous subarray of a list of ints.",
 "def max_subarray(a):\n    b=c=a[0]\n    for x in a[1:]:\n        c=max(x,c+x); b=max(b,c)\n    return b",
 [([[-2,1,-3,4,-1,2,1,-5,4]], 6), ([[-3,-1,-2]], -1), ([[5]], 5), ([[1,2,3]], 6), ([[2,-1,2,-1,2]], 4)])
task("caesar", "caesar", "Caesar-shift a string by k (may be negative or >26). Only letters are shifted, preserving case; other characters are unchanged.",
 "def caesar(s,k):\n    o=''\n    for c in s:\n        if c.isascii() and c.isalpha():\n            b=ord('a') if c.islower() else ord('A')\n            o+=chr((ord(c)-b+k)%26+b)\n        else: o+=c\n    return o",
 [(["abc",1], "bcd"), (["xyz",3], "abc"), (["Hello, World!",5], "Mjqqt, Btwqi!"), (["abc",-1], "zab"), (["abc",52], "abc")])
task("spiral", "spiral", "Return the elements of a 2D matrix (list of lists) in clockwise spiral order starting at the top-left.",
 "def spiral(m):\n    o=[]\n    m=[r[:] for r in m]\n    while m:\n        o+=m.pop(0)\n        m=[list(r) for r in zip(*m)][::-1]\n    return o",
 [([[[1,2,3],[4,5,6],[7,8,9]]], [1,2,3,6,9,8,7,4,5]), ([[[1,2],[3,4],[5,6]]], [1,2,4,6,5,3]), ([[]], []), ([[[1]]], [1]), ([[[1,2,3,4]]], [1,2,3,4])])
task("lis_len", "lis_len", "Return the length of the longest STRICTLY increasing subsequence of a list of ints.",
 "def lis_len(a):\n    t=[]\n    import bisect\n    for x in a:\n        i=bisect.bisect_left(t,x)\n        if i==len(t): t.append(x)\n        else: t[i]=x\n    return len(t)",
 [([[10,9,2,5,3,7,101,18]], 4), ([[]], 0), ([[1,1,1]], 1), ([[1,2,3,4]], 4), ([[4,3,2,1]], 1), ([[0,8,4,12,2]], 3)])
task("edit_distance", "edit_distance", "Return the Levenshtein edit distance (insert, delete, substitute; each cost 1) between two strings.",
 "def edit_distance(a,b):\n    p=list(range(len(b)+1))\n    for i,x in enumerate(a,1):\n        c=[i]\n        for j,y in enumerate(b,1): c.append(min(p[j]+1,c[j-1]+1,p[j-1]+(x!=y)))\n        p=c\n    return p[-1]",
 [(["kitten","sitting"], 3), (["",""], 0), (["abc",""], 3), (["flaw","lawn"], 2), (["same","same"], 0), (["intention","execution"], 5)])
task("coin_ways", "coin_ways", "Return the number of distinct combinations (order does not matter) of the given coin denominations that sum to amount. amount 0 has exactly 1 way.",
 "def coin_ways(coins,amount):\n    d=[1]+[0]*amount\n    for c in coins:\n        for i in range(c,amount+1): d[i]+=d[i-c]\n    return d[amount]",
 [([[1,2,5],5], 4), ([[2],3], 0), ([[1],0], 1), ([[1,2,3],4], 4), ([[2,5,3,6],10], 5)])
