"""
# day 6 roman to integer
class Solution(object):
    def romanToInt(self, s):
        res = 0
        values = {
            "I": 1,
            "V": 5,
            "X": 10,
            "L": 50,
            "C": 100,
            "D": 500,
            "M": 1000
        }

        

        for i in range(len(s)):
            if i + 1 < len(s) and values[s[i]] < values[s[i + 1]]:
                res -= values[s[i]]
            else:
                res += values[s[i]]

        return res
"""
"""
# day 7 median of two sorted arrays
class Solution(object):
    def findMedianSortedArrays(self, nums1, nums2):
        nums = sorted(nums1 + nums2)
        n = len(nums)
        if n % 2 == 0:
            return (nums[n // 2 - 1] + nums[n // 2]) / 2.0
        else:
            return nums[n // 2]
"""
"""
# day 8 reverse integer
class Solution(object):
    def reverse(self, x):
        sign = -1 if x < 0 else 1
        x *= sign
        reversed = 0

        while x != 0:
            digit = x % 10
            reversed = reversed * 10 + digit
            x //= 10

        reversed *= sign

        # Check for overflow
        if reversed < -2**31 or reversed > 2**31 - 1:
            return 0

        return reversed
"""
"""
# day 9 largest common prefix
class Solution(object):
    def longestCommonPrefix(self, strs):
        if not strs:
            return ""

        prefix = strs[0]

        for i in range(1, len(strs)):
            while strs[i].find(prefix) != 0:
                prefix = prefix[:-1]
                if not prefix:
                    return ""

        return prefix
"""
"""
# day 10 integer to roman
class Solution(object):
    def intToRoman(self, num):
        values = [
            (1000, "M"),
            (900, "CM"),
            (500, "D"),
            (400, "CD"),
            (100, "C"),
            (90, "XC"),
            (50, "L"),
            (40, "XL"),
            (10, "X"),
            (9, "IX"),
            (5, "V"),
            (4, "IV"),
            (1, "I")
        ]

        Res = ""
        for value, symbol in values:
            while num >= value:
                Res += symbol
                num -= value

        return Res
"""

"""
# day 11 string to integer (atoi)

class Solution(object):
    def myAtoi(self, s):
        s = s.strip()
        if not s:
            return 0

        sign = 1
        if s[0] == '-':
            sign = -1
            s = s[1:]
        elif s[0] == '+':
            s = s[1:]

        res = 0
        for char in s:
            if char.isdigit():
                res = res * 10 + int(char)
            else:
                break

        res *= sign

        # Clamp the result to the 32-bit signed integer range
        res = max(-2**31, min(res, 2**31 - 1))

        return res
"""
"""
# day 12 longest palindromic substring
class Solution(object):
    def longestPalindrome(self, s):
        def expandAroundCenter(s, left, right):
            substring = ""
            max_length = 0
            while left >= 0 and right < len(s) and s[left] == s[right]:
                if right - left + 1 > max_length:
                    max_length = right - left + 1
                    substring = s[left:right +1]
                left -=1
                right += 1
            return substring

        result = ''
        for i in range(len(s)):
            odd = expandAroundCenter(s, i, i)
            even = expandAroundCenter(s, i, i + 1)

            if len(odd) > len(result):
                result = odd
            if len(even) > len(result):
                result = even

        return result
"""

# day 13 single number
"""
class solution(object):
    def singleNumber(self, nums):
        ans = 0
        for num in nums:
            ans ^= num
        return ans
"""

# day 13 running sum of 1d array
"""
class Solution(object):
    def runningSum(self, nums):
        for i  in range(1, len(nums)):
            nums[i] = nums[i] + nums[i-1]
        return nums
"""

# day 13 shuffle the array
"""
class Solution(object):
    def shuffle(self, nums, n):
        arr = []
        for i in range(0, n):
            arr.append(nums[i])
            arr.append(nums[i+n])
        return arr
"""

# day 13 concatenation of array
"""
class Solution(object):
    def getConcatenation(self, nums):
        return nums + nums
"""

#  day 14 valid parenthesis
"""
class solution(object):
    def isValid(self, s):
        stack = []
        mapping = {")": "(", "}": "{", "]": "["}

        for char in s:
            if char in mapping:
                top_element = stack.pop() if stack else '#'
                if mapping[char] != top_element:
                    return False
            else:
                stack.append(char)

        return not stack
"""

# day 15 length of last word
"""
class Solution(object):
    def lengthOfLastWord(self, s):
        word = s.strip().split(' ')
        if not word:
            return 0
        return len(word[-1])
"""
# day 15 sqrt(x)
"""
class Solution(object):
    def mySqrt(self, x):
        if x < 2:
            return x

        left, right = 1, x // 2
        while left <= right:
            mid = (left + right) // 2
            if mid * mid == x:
                return mid
            elif mid * mid < x:
                left = mid + 1
            else:
                right = mid - 1

        return right
"""

# day 16 plus one
"""
class Solution(object):
  def plusOne(self, digits):
    n = len(digits)
    for i in range(n-1, -1, -1):
      if digits[i] < 9:
        digits[i] += 1
        return digits
      digits[i] = 0
    return [1] + digits
"""

# day 16 climbing stairs
"""
class Solution(object):
    def climbStairs(self, n):
        if n <= 2:
            return n
        a, b = 1, 2
        for _ in range(3, n + 1):
            a, b = b, a + b
        return b
"""

# day 17 sum of square of special elements
"""
class Solution(object):
    def sumOfSquares(self, nums):
        n = len(nums)
        total = 0
        for i in range(len(nums)):
            if n % (i + 1) == 0:
                total += nums[i] ** 2
        return total
"""

#  day 18 number of 1 bits
"""
class Solution(object):
    def hammingWeight(self, n):
        count = 0
        while n:
            count += n & 1
            n >>= 1
        return count
"""

# day 18 valid anagram
"""
class Solution(object):
    def isAnagram(self, s, t):
        if len(s) != len(t):
            return False
        counts = {}
        for char in s:
            counts [char] = counts.get(char, 0) + 1
        for char in t:
            if char not in counts or counts[char] == 0:
                return False
            counts[char] -= 1
        return True
"""

#  day 19 generate parenthesis
"""
class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        result = []

        def backtrack(path, open_count, close_count):
            # Base case: a complete combination
            if len(path) == 2 * n:
                result.append(path)
                return

            if open_count < n:
                backtrack(path + "(", open_count + 1, close_count)

            if close_count < open_count:
                backtrack(path + ")", open_count, close_count + 1)

        backtrack("", 0, 0)
        return result
"""

# day 19 happy number
"""
class solution(object):
    def isHappy(self, n):
        seen = set()
        while n != 1:
            if n in seen:
                return False
            seen.add(n)
            total = 0
            while n > 0:
                digit = n % 10
                total += digit ** 2
                n //= 10
            n = total
        return True
"""

# day 20 excel sheet column title
"""
class Solution(object):
    def convertToTitle(self, columnNumber):
        capitals = [chr(x) for x in range(ord('A'), ord('Z') + 1)]
        result = []
        while columnNumber > 0:
            result.append(capitals[(columnNumber-1)%26])
            columnNumber = (columnNumber-1) // 26
        result.reverse()
        return ''.join(result)
"""

# day 20 excel sheet coumn number
"""
from string import ascii_uppercase as asc
class Solution(object):
    def titleToNumber(self, columnTitle):
        d = {asc[i]: i+1 for i in range(len(asc))}
        s = columnTitle[::-1]
        count = 0
        for i,j in enumerate(s):
            count += d[j]*(26**i)
        return count
"""

#  day 21 add binary
"""
class Solution(object):
    def addBinary(self, a, b):
        return bin(int(a,2) + int(b,2)).replace('0b', '')
"""

# day 21 power of two
"""
class solution(object):
    def isPowerOfTwo(self, n):
        binary = bin(n).replace('0b', '')
        if (n>=0 and binary.count('1') == 1):
            return True
        else:
            return False
"""

# day 22 base 7
"""
class Solution(object):
    def convertToBase7(self, num):
        result = ''
        n = num
        num = abs(num)
        if (num == 0): return '0'
        while (num > 0):
            rem = num%7
            result += str(rem)
            num = num // 7
        if (n<0):
            return '-' +result[::-1]
        else:
            return result[::-1]
"""

# day 23 add digits
"""
class Solution(object):
    def SumOfDigits(num):
        summ = 0
        for i in str(num):
            summ += int(i)
        return summ
    def addDigits(self, num):
        while(len(str(num)) != 1):
            num = self.SumOfDigits(num)
        return num
"""

# day 24 missing number
"""
class Solution(object):
    def missingNumber(self, nums):
        nums_set = set(nums)
        n = len(nums) + 1
        for number in range(n):
            if number not in nums_set:
                return number
"""

#  day 25 count days spent together
"""
class Solution(object):
    def countDaysTogether(self, arriveAlice, leaveAlice, arriveBob, leaveBob):
        start = max(arriveAlice, arriveBob)
        end = min(leaveAlice, leaveBob)
        if start > end:
            return 0
        days = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
        def day_of_year(date):
            month, day = map(int, date.split('-'))
            return sum(days[:month-1]) + day
        return day_of_year(end) - day_of_year(start) + 1
"""

# day 26 count primes
"""
class Solution(object):
    def countPrimes(self, n):
        truth = [True] * n

        if n < 2:
            return 0

        truth[0], truth[1] = False, False

        i = 2
        while i * i < n:
            if truth[i]:
                for j in range(i * i, n, i):
                    truth[j] = False
            i += 1

        return truth.count(True)
"""

# day 27 reverse string
"""
class Solution(object):
    def reverseString(self, s):
       left, right = 0 , len(s) - 1
       while left < right:
           s[left], s[right] = s[right], s[left]
           left, right = left + 1, right - 1
"""

# day 27 two sum II input array is sorted
"""
class Solution(object):
    def removeDuplicates(self, nums):
        i = 0
        while (i < len(nums)):
            j = i + 1
            while (j < len(nums) and nums[i] == nums[j]):
                nums.pop(i)
            i = j
"""

# day 28 group anagrams
"""
class Solution(object):
    def groupAnagrams(self, strs):
        d = {}
        for word in strs:
            key = ''.join(sorted(word))
            if key not in d:
                d[key] = []
            d[key].append(word)
        return list(d.values())
"""

# day 29 add strings
"""
class solution(object):
    def addStrings(self, num1, num2):
        res = []
        carry = 0
        p1 = len(num1)-1
        p2 = len(num2)-1
        while p1 >= 0 or p2 >= 0:
            x1 = ord(num1[p1]) - ord('0') if p1 >= 0 else 0
            x2 = ord(num2[p2]) - ord('0') if p2 >= 0 else 0
            value = (x1 + x2 + carry) % 10
            carry = (x1 + x2 + carry) // 10
            res.append(value)
            p1 -= 1
            p2 -= 1
        if carry:
            res.append(carry)
        return ''.join(str(x) for x in res[::-1])
"""

# day 29 fibonacci number
"""
class Solution(object):
    def fib(self, n):
        if n <= 1:
            return n
        a, b = 0, 1
        for _ in range(2, n + 1):
            a, b = b, a + b
        return b
""" 

# day 30 perfect number
"""
class Solution(object):
    def checkPerfectnumber(self, num):
        sum = 0
        for i in range(1, int(num**0.5) + 1):
            if (num % i == 0):
                sum += i
                if (i * i != num):
                    sum += num //i
        return sum - num == num
"""

# day 30 converting a number into hexadecimal
"""
class Solution(object):
    def toHex(self, num):
        if num == 0:
            return "0"
        characters = "0123456789abcdef"
        result = ""
        while num < 0:
            num += 2**32
        while num > 0:
            result = characters[num % 16] + result
            num //= 16
        return result
"""

# day 31 minimum moves to equal array elements
"""
class Solution(object):
    def minMoves(self, nums):
        mx = max(nums)
        return sum(mx - x for x in nums)
"""

# day 32 valid palindrome
"""
class Solution(object):
    def isPalindrome(self, s):
        r = ''
        for i in s:
            if (i.isalnum()):
                r += i
        r = r.lower()
        if (r == r[::-1]):
            return True
        else:
            return False
"""

#  day 32 isomorphic strings
"""
class Solution(object):
    def isIsomorphic(self, s, t):
        if (len(s) != len(t)):
            return False
        mapping = {}
        for i,j in zip(s, t):
            mapping[i] = j
        if (len(set(mapping.values())) != len(mapping.values())):
            return False
        newStr = ''
        for i in s:
            newStr += mapping[i]
        if (newStr == t):
            return True
        else:
            return False
"""

# day 33 longest palindrome
"""
class Solution(object):
    def longestPalndrome(self, s):
        length = 0
        count = {}
        for i in s:
            if (i not in count):
                count[i] = 1
            else:
                count[i] += 1
        for k,v in count.items():
            length += v // 2 * 2
            if (length % 2 == 0 and v % 2 == 1):
                length += 1
        return length
"""

# day 34 gray code
"""
class Solution(object):
    def graycode(self, n):
        res = []
        for x in range(0, 2**n):
            res.append(x ^ (x >> 1))
        return res
"""

# day 34 merge two sorted lists
"""
class Solution(object):
    def mergeTwoLists(self, list1, list2):
        head = ListNode()
        temp1, temp2, temp3 = list1, list2, head
        while (temp1 is not None and temp2 is not None):
            if (temp1.val <= temp2.val):
                temp3.next = temp1
                temp1 = temp1.next
            else:
                temp3.next = temp2
                temp2 = temp2.next
            temp3 = temp3.next
        if (temp1 is not None):
            temp3.next = temp1
        if (temp2 is not None):
            temp3.next = temp2
        head = head.next
        return head
"""

# day 35 zigzag conversion
"""
class Solution(object):
    def convert(self, s, numRows):
        if numRows == 1 or numRows >= len(s):
            return s
        L = [''] * numRows
        index = 0
        step = 1
        for x in s:
            L[index] += x
            if index == 0:
                step = 1
            elif index == numRows - 1:
                step = -1
            index += step
        return "".join(L)
"""

# day 36 find the difference
"""
class Solution(object):
    def findTheDifference(self, s, t):
        count_s, count_t = 0, 0
        for i in s:
            count_s += ord(i)
        for i in t:
            count_t += ord(i)
        return chr(count_t - count_s)
"""

# day 37 find the index of the first occurrence in a string
"""
class Soluton(object):
    def strStr(self, haystack, needle):
        if needle in haystack:
            return haystack.index(needle)
        return -1
        for i in range(len(haystack)):
            for j in range(len(needle)):
                if haystack[i + j] != needle[j]:
                    break
                else:
                    return i
"""

# day 38 contains duplicate
"""
class Solution(object):
    def ContainDuplicate(self, nums):
        s = set()
        for i in nums:
            if (i in s):
                return True
            s.add(i)
        return False
"""

# day 39 number of subarrays with odd sum
"""
class Solution(object):
    def numOfSubarrays(self, arr):
        res = 0
        prefixsum = 0
        odd = 0
        even = 1
        for num in arr:
            prefixsum += num
            if prefixsum % 2 == 0:
                res += odd
                even += 1
            else:
                res += even
                odd += 1
        return res % (10**9 + 7)
"""

# day 40 calculate digit sum of a string
"""
class Solution(object):
    def digitSum(self, s, k):
        while len(s) > k:
            new_s = ""
            for i in range(0, len(s), k):
                group = s[i:i+k]
                group_sum = sum(int(digit) for digit in group)
                new_s += str(group_sum)
            s = new_s
        return s
"""

# day 41 remove element
"""
class Solution(object):
    def removeElement(self, nums, val):
        i = 0
        for j in range(len(nums)):
            if nums[j] != val:
                nums[i] = nums[j]
                i += 1
        return i
"""

# day 41 ugly number
"""
class Solution(object):
    def isUgly(self, n):
        if n <= 0:
            return False
        for x in [2, 3, 5]:
            while n % x == 0:
                n = n / x
        return n == 1
"""

# day 42 3sum
"""
class Solution(object):
    def threeSum(self, nums):
        result = set()
        for i in range(0, len(nums)):
            my_set = set()
            for j in range(i + 1, len(nums)):
                third = -(nums[i] + nums[j])
                if third in my_set:
                    temp = [nums[i], nums[j], third]
                    temp.sort()
                    result.add(tuple(temp))
                my_set.add(nums[j])
        return [list(ans) for ans in result]
"""

# day 42 max consecutive ones
"""
class Solution(object):
    def findMaxConsecutiveOnes(self, nums):
        count = 0 
        max_count = 0
        for i in range(0, len(nums)):
            if nums[i] == 1:
                count += 1
            else:
                max_count = max(max_count, count)
                count = 0
        return max(max_count, count)
"""

# day 43 check if all 'a's appear before all 'b's
"""
class Solution(object):
    def checkString(self, s):
        found_b = False
        for char in s:
            if char == 'b':
                found_b = True
            elif char == 'a' and found_b:
                return False
        return True
"""

#  day 43 remove duplicate from sorted list
"""
class Solution(object):
    def removeDuplicates(self, head):
        if not head:
            return None
        current = head
        while current and current.next:
            if current.val == current.next.val:
                current.next = current.next.next
            else:
                current = current.next
        return head
"""

# day 43 set mismatch
"""
from collections import Counter
class Solution(object):
    def findErrorNums(self, nums):
        rep = None
        mis = None
        n = len(nums)
        lookup = Counter(nums)
        for i in range(1, n + 1):
            if i not in lookup:
                mis = i
            if lookup[i] > 1:
                rep = i
        return [rep, mis]
"""

#  day 44 how many numbers are smaller than the current number
"""
class Solution(object):
    def smallerNumbersThanCurrent(self, nums):
        return [sorted(nums).index(num) for num in nums]
"""

#  day 45 find all numbers disappeared in an array
"""
class Solution(object):
    def findDisappearedNumbers(self, nums):
        n= len(nums)
        nums = set(nums)
        result = []
        for i in range(1, n + 1):
            if i not in nums:
                result.append(i)
        return result
"""

# day 45 Build an Array With Stack Operations
"""
class Solution(object):
    def buildArray(self, target, n):
        result = []
        current = 1
        for num in target:
            while current < num:
                result.append("Push")
                result.append("Pop")
                current += 1
            result.append("Push")
            current += 1
        return result
"""

# day 46 Evaluate a reverse polish notation
"""
class Solution(object):
    def evalRPN(self, tokens):
        operators = {"+", "-", "*", "/"}
        stack = []
        for token in tokens:
            if token in operators:
                b = stack.pop()
                a = stack.pop()
                if token == "+":
                    stack.append(a + b)
                elif token == "-":
                    stack.append(a - b)
                elif token == "*":
                    stack.append(a * b)
                else:
                    stack.append(int(float(a) / b))
            else:
                stack.append(int(token))
        return stack[0]
"""

# day 46 Exclusive Time of functions
"""
class Solution(object):
    def exclusivetime(self, n, logs):
        execution_time = [0] * n
        stack = []
        prev_start_time = 0
        for log in logs:
            func_id, call_type, timestamp = log.split(":")
            func_id = int(func_id)
            timestamp = int(timestamp)
            if call_type == "start":
                if stack:
                    execution_time[stack[-1]] += timestamp - prev_start_time
                stack.append(func_id)
                prev_start_time = timestamp
            else:
                execution_time[stack.pop()] += timestamp - prev_start_time + 1
                prev_start_time = timestamp + 1
        return execution_time
"""

# day 47 final price with a special discount in a shop
"""
class solution(object):
    def finalPrices(self, prices):
        res = [p for p in prices]
        stack =[]
        for i in range(len(prices)):
            while stack and prices[stack[-1]] >= prices[i]:
                j = stack.pop()
                res[j] -= prices[i]
            stack.append(i)
        return res
"""

# day 47 daily temperatures
"""
class Solution(object):
    def dailyTemperatures(self, temperatures):
        stack = []
        ans = [0] * len(temperatures)
        for x in range(len(temperatures)):
            while stack and temperatures[stack[-1]] < temperatures[x]:
                index = stack.pop()
                ans[index] = x - index
            stack.append(x)
        return ans
"""

# day 48 largest rectangle in histogram
"""
class Solution(object):
    def largestRectangleArea(self, heights):
        n = len(heights)
        st = []
        max_area = 0
        for i in range(n + 1):
            h = 0 if i == n else heights[i]
            while st and h < heights[st[-1]]:
                height = heights[st.pop()]
                width = i if not st else i - st[-1] -1
                max_area = max(max_area, height * width)
            st.append(i)
        return max_area
"""

# day 48 first matching character from both ends
"""
class Solution(object):
    def firstMatchingCharacter(self, s):
        n = len(s)
        for i in range(n // 2 + 1):
            if s[i] == s[n - 1 - i]:
                return i
        return -1
"""

# day 49 Resulting string after adjacent removals
"""
class Solution(object):
    def removeDuplicates(self, s):
        stack = []
        for char in s:
            if stack and abs(ord(stack[-1]) - ord(char)) in (1, 25):
                stack.pop()
            else:
                stack.append(char)
        return ''.join(stack)
"""

# day 50 number of students unable to eat lunch
"""
class Solution(object):
    def countStudents(self, students, sandwiches):
        from collections import deque
        students_queue = deque(students)
        sandwiches_queue = deque(sandwiches)
        rotations = 0
        while students_queue and rotations < len(students_queue):
            if students_queue[0] == sandwiches_queue[0]:
                students_queue.popleft()
                sandwiches_queue.popleft()
                rotations = 0
            else:
                students_queue.append(students_queue.popleft())
                rotations += 1
        return len(students_queue)
"""

# day 50 time to buy tickets
"""
class Solution(object):
    def timeRequiredToBuy(self, tickets, k):
        time = 0
        n = len(tickets)
        for person in range(n):
            if person <= k:
                time += min(tickets[person], tickets[k])
            else:
                time += min(tickets[k] - 1, tickets[person])
        return time
"""

# day 51 container with most water
"""
class Solution(object):
    def maxArea(self, height):
        left = 0
        right = len(height) - 1
        max_area = float('-inf')
        while left < right:
            area = min(height[left], height[right]) * (right - left)
            max_area = max(max_area, area)
            if height[left] < height[right]:
                left += 1
            else:
                right -= 1
        return max_area
"""

# day 51 reular expression matching
"""
class Solution(object):
    def isMatch(self, s, p):
        memo = {}
        def dp(i, j):
            if (i, j) not in memo:
                if j == len(p):
                    ans = i ==len(s)
                else:
                    first_match = i < len(s) and p[j] in {s[i], '.'}
                    if j + 1 < len(p) and p[j + 1] == '*':
                        ans = dp(i, j + 2) or (first_match and dp(i + 1, j))
                    else:
                        ans = first_match and dp(i + 1, j + 1)
                memo[(i, j)] = ans
            return memo[i, j]
        return dp(0,0)
"""

# day 52 minimum average difference
"""
class Solution(object):
    def minimumAverrageDifference(self, nums):
        n = len(nums)
        total_sum = sum(nums)
        curr_sum = 0
        min_avg_diff = float('inf')
        ans = -1
        for i in range(n):
            curr_sum += nums[i]
            left_part_avg = curr_sum // (i + 1)
            right_part_avg = 0
            if i != n - 1:
                right_part_avg = (total_sum - curr_sum) // (n - i - 1)
            curr_diff = abs(left_part_avg - right_part_avg)
            if curr_diff < min_avg_diff:
                min_avg_diff = curr_diff
                ans = i
        return ans
"""

# day 52 3sum closest
"""
class Solution(object):
    def threeSumClosest(self, nums, target):
        nums.sort()
        distance = float('inf')
        for indx in range(len(nums) - 2):
            l, r = indx + 1, len(nums) - 1
            new_target = target - nums[indx]
            while l < r:
                sum_val = nums[l] + nums[r]
                if abs(distance) > abs(new_target - sum_val):
                    distance  = new_target - sum_val
                if sum_val == new_target:
                    return target
                elif sum_val < new_target:
                    l += 1
                else:
                    r -= 1
        return target - distance
"""

# day 53 implementation of queue using stacks
"""
class MyQueue(object):
    def __init__(self):
        self.stk1 = []
        self.stk2 = []

    def push(self, x):
        self.stk1.append(x)

    def pop(self):
        for i in range(len(self.stk1)):
            self.stk2.append(self.stk1.pop(-1))
        popped = self.stk2.pop(-1)
        for i in range(len(self.stk2)):
            self.stk1.append(self.stk2.pop(-1))
        return popped

    def peek(self):
        for i in range(len(self.stk1)):
            self.stk2.append(self.stk1.pop(-1))
        peeked = self.stk2[-1]
        for i in range(len(self.stk2)):
            self.stk1.append(self.stk2.pop(-1))
        return peeked

    def empty(self):
        if len(self.stk1) == 0:
            return True
        else:
            return False
"""

# day 53 matching substring after replacement
"""
class Solution(object):
    def matchReplacement(self, s, sub, mappings):
        from collections import defaultdict
        n, m = len(s), len(sub)
        unique = set()
        for i in range(m - 1, n): unique.add(s[i - m + 1:i + 1])
        mp = defaultdict(set)
        for old, new in mappings: mp[new].add(old)
        for u in unique:
            if sub == u: return True
            valid = True
            for i in range(m):
                if sub[i] == u[i] or (u[i] in mp and sub[i] in mp[u[i]]):
                    continue
                else:
                    valid = False
                    break
            if not valid: continue
            return True
        return False
"""

# day 54 remove nth node from end of the list
"""
class Solution(object):
    def removeNthFromEnd(self, head, n):
        slow = head
        fast = head
        for _ in range(n):
            fast = fast.next
        if fast == None:
            return head.next
        while fast.next is not None:
            slow = slow.next
            fast = fast.next
        slow.next = slow.next.next
        return head
"""

# day 54 4sum
"""
class Solution(object):
    def fourSum(self, nums, target):
        n= len(nums)
        ans =  []
        nums.sort()
        for i in range(0, n):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            for j in range(i + 1, n):
                if j > i + 1 and nums[j] == nums[j - 1]:
                    continue
                k = j + 1
                l = n - 1
                while k < l:
                    total = nums[i] + nums[j] + nums[k] + nums[l]
                    if total == target:
                        ans.append([nums[i], nums[j], nums[k], nums[l]])
                        k += 1
                        l -= 1 
                        while k < l and nums[k] == nums[k - 1]:
                            k += 1
                        while l > k and nums[l] == nums[l + 1]:
                            l -= 1
                    elif total < target:
                        k += 1
                    else:
                        l -= 1
        return ans
"""

# day 55 replace element in an array
"""
class Solution(object):
    def arrayChange(self, nums, operations):
        mp =dict()
        for x, y in reversed(operations):
            mp[x] = mp.get(y, y)
        return [mp.get(x, x) for x in nums]
"""

# day 55 susequence after one replacement
"""
class Solution(object):
    def canMakeSubsequence(self, s, t):
        n, m = len(s), len(t)
        a, b = 0, 0
        for c in t:
            if s[b] == c and b < n:  b += 1
            b = max(b, min(a + 1, n))
            if s[a] == c and a < n:  a += 1
            if b == n: return True
        return False
"""

# day 56 letter combination of phone number
"""
class Solution(object):
    def letterCombinations(self, digits):
        if not digits:
            return 
        char_map = {
           "2" : "abc",
           "3" : "def",
           "4" : "ghi",
           "5" : "jkl",
           "6" : "mno",
           "7" : "pqrs",
           "8" : "tuv",
           "9" : "wxyz"
       }
        result = []
        def solve(index, subset):
            
            if index >= len(digits):
               result.append("".join(subset))
               return
            for ch in char_map[digits[index]]:
                subset.append(ch)
                solve(index + 1, subset)
                subset.pop()
        solve(0,[])
        return result
"""

# day 57 replace all digits with character
"""
class Solution(object):
    def replaceDigits(self, s):
        chars = list(s)
        for i in range(1, len(chars), 2):
            chars[i] = chr(ord(chars[i - 1]) + int(chars[i]))
        return ''.join(chars)
"""

#  day 57 swap node in pairs
"""
class Soluion(object):
    def swapPairs(self, head):
        dummy_head = ListNode()
        dummy_head.next = head
        curr = dummy_head
        while curr.next and curr.next.next:
            temp1 = curr.next
            temp2 = curr.next.next
            curr.next, temp2.next, temp1.next = temp2, temp1, temp2.next
            curr = temp1
        return dummy_head.next
"""

# day 58 divide two integers
"""
class Solution(object):
    def divide(self, dividend, divisor):
        neg = (dividend < 0) != (divisor < 0)
        a, b = abs(dividend), abs(divisor)
        q = 0
        while a >= b:
            chunk, power = b, 1
            while (chunk << 1) <= a:
                chunk <<= 1
                power <<= 1
            a -= chunk
            q += power
        if neg:
            return -q
        return min(q, 2147483647)
"""

# day 58 merge k sorted lists
"""
import heapq
class solution(object):
    def mergeKlists(self, lists):
        heap =[]
        head = ListNode(-1)
        root = head
        for idx, element in enumerate(lists):
            if element:
                heapq.heappush(heap, (element.val, idx, element))
        while heap:
            val, idx, node = heapq.heappop(heap)
            head.next = ListNode(val)
            head = head.next
            if node.next:
                heapq.heappush(heap, (node.next.val, idx, node.next))
        return root.next
"""

# day 59 Reverse nodes in K group
"""
class Solution(object):
    def reverseKgroup(self, head, k):
        dummy = ListNode(0)
        dummy.next = head
        group_prev = dummy
        while True:
            kth = self.getkth(group_prev, k)
            if not kth:
                break
            group_next = kth.next
            prev, curr = kth.next, group_prev.next
            while curr != group_next:
                temp = curr.next
                curr.next = prev
                prev = curr
                curr = temp
            temp = group_prev.next
            group_prev.next = kth
            group_prev = temp
        return dummy.next
    def getkth(self, curr, k):
        while curr and k > 0:
            curr = curr.next
            k -= 1
        return curr
"""

# day 59 substring with concatenation of all words
"""
class Solution(object):
    def findSubstring(self, s, words):
        if not s or not words:
            return []
        word_length= len(words[0])
        count = len(words)
        total_length = count * word_length
        result = []
        word_count = {}
        for word in words:
            if word in word_count:
                word_count[word] += 1
            else:
                word_count[word] = 1
        for i in range(word_length):
            left = i
            sub_count = {}
            count = 0
            for j in range(i, len(s) - word_length + 1, word_length):
                sub_word = s[j:j + word_length]
                if sub_word in word_count:
                    if sub_word in sub_count:
                        sub_count[sub_word] += 1
                    else:
                        sub_count[sub_word] = 1
                    count += 1
                    while sub_count[sub_word] > word_count[sub_word]:
                        sub_count[s[left: left + word_length]] -= 1
                        count -= 1
                        left += word_length
                    if count == len(words):
                        result.append(left)
                else:
                    sub_count.clear()
                    count = 0
                    left = j + word_length
        return result
"""

# day 60 nim game
"""
class Solution(object):
    def canWinNim(self, n):
        if (n % 4 == 0):
            return False
        else:
            return True
"""

# day 60 multiply strings
"""
class Solution(object):
    def multiply(self, num1, num2):
        if num1 == "0" or num2 == "0":
            return "0"
        n, m = len(num1), len(num2)
        result = [0] * (n + m)
        for i in range(n - 1, -1, -1):
            for j in range(m - 1, -1, -1):
                mul = int(num1[i]) * int(num2[j])
                p1 = i + j
                p2 = i + j + 1
                total = mul + result[p2]
                result[p2] = total % 10
                result[p1] += total // 10
        ans = "".join(map(str, result))
        return ans.lstrip("0")
"""

# day 61 Fraction to recurring to decimal
"""
class Solution(object):
    def fractionToDecimal(self, numerator, denominator):
        if numerator == "0":
            return "0"
        res = []
        if (numerator < 0) and (denominator > 0):
            numerator = abs(numerator)
            res.append("-")
        elif (denominator < 0) and (numerator > 0):
            denominator = abs(denominator)
            res.append("-")
        res.append(str(numerator // denominator))
        remainder = numerator % denominator
        if remainder == 0:
            return "".join(res)
        res.append(".")
        s = dict()
        while remainder:
            if remainder in s:
                res.insert(s[remainder], "(")
                res.append(")")
                break
            s[remainder] = len(res)
            remainder = remainder * 10
            res.append(str(remainder // denominator))
            remainder = remainder % denominator
        return "".join(res)
"""

# day 62 valid perfect square
"""
class solution(object):
    def isPerfectSquare(self, num):
        i = 1
        while (num > 0):
            num -= i
            i += 2
        return num == 0
"""

# day 62 arranging coins
"""
class Soluton(object):
    def arrangeCoins(self, n):
        return (int)((2 * n + 0.25) ** 0.5 - 0.5)
"""

# day 63 check if string is a prefix of an  array
"""
class Solution(object):
    def isPrefixString(self, s, words):
        pos = 0
        for w in words:
            if s[pos:pos + len(w)] != w:
                return False
            pos += len(w)
            if pos == len(s):
                return True
        return False
"""

# day 63 fizz buzz
"""
class Solution(object):
    def fizzBuzz(self, n):
        result = []
        for i in range(1, n + 1):
            s = ''
            if (i % 3 == 0):
                s += 'Fizz'
            if (i % 5 == 0):
                s += 'Buzz'
            if (s == ''):
                s += str(i)
            result.append(s)
        return result
"""

# day 64 Sum of subarray ranges
"""
class Solutom(object):
    def subArrayRanges(self, nums):
        ans = cur = 0  
        highs, lows = [], []  
        for x in nums:
            cnt = 1
            while highs and highs[-1][0] <= x:
                v, c = highs.pop()
                cur += (x - v) * c  
                cnt += c
            highs.append((x, cnt))
            cnt = 1
            while lows and lows[-1][0] >= x:
                v, c = lows.pop()
                cur += (v - x) * c  
                cnt += c
            lows.append((x, cnt))
            ans += cur
        return ans
"""

# day 65 Integer break
"""
class Solution(object):
    def integerBreak(self, n):
        if n <= 3:
            return n - 1
        if n % 3 == 0:
            return pow(3, n//3)
        if n % 3 == 1:
            return 2*2*pow(3, (n - 4)//3)
        if n % 3 == 2:
            return 2*3*pow(3, (n- 5)//3)
"""

# day 65 perfect square
"""
class Solution(object):
    def numSquares(self, n):
        dp = [float('inf')] * (n + 1)
        dp[0] = 0
        count = 1
        while count * count <= n:
            sq = count * count
            for i in range(sq, n + 1):
                dp[i] = min(dp[i - sq] + 1, dp[i])
            count += 1
        return dp[n]
"""

# day 66 Minimum deletion for at most k distincts characters
"""
class Solution(object):
    def minDeletion(self, s, k):
        counts = sorted(map(s.count, set(s)))
        extra = max(0, len(counts) - k)
        return sum(counts[:extra])
"""

# day 66 Bulb switcher
"""
class Solution(object):
    def bulbswitch(self, n):
        count = 0
        i = 1
        while i*i <= n:
            count += 1
            i += 1
        return count
"""

# day 67 power of three
"""
class Solution(object):
    def isPowerOfThree(self, n):
        return n > 0 and 1162261467 % n == 0
"""

#  day 67 Power of four
"""
import math
class Solution(object):
    def isPowerOfFour(self, n):
        if (n < 1):
            return False
        x = math.log10(n)/math.log10(4)
        return x % 1 == 0
"""

# day 68 Ugly number 2 
"""
class Solution(object):
    def nthUglyNumber(self, n):
        ugly_nums_list = [1]
        two_position = 0
        three_position = 0
        five_position = 0
        while len(ugly_nums_list) < n:
            by2 = ugly_nums_list[two_position] * 2;
            by3 = ugly_nums_list[three_position] * 3;
            by5 = ugly_nums_list[five_position] * 5;
            minimum = min(by2, by3, by5)
            ugly_nums_list.append(minimum)
            if minimum == by2:
                two_position += 1
            if minimum == by3:
                three_position += 1
            if minimum == by5:
                five_position += 1
        return ugly_nums_list[-1]
"""

# day 68 Rotating image
"""
class Solution(object):
    def rotate(self, matrix):
        n = len(matrix)
        for i in range(0, n - 1):
            for j in range(i + 1, n):
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
        for i in range(n):
            matrix[i].reverse()
        return matrix
"""

# day 69 Minimum lights to illuminate a road
"""
class Solution(object):
    def minLights(self, lights):
        n = len(lights)
        diff = [0] * (n + 1)
        for i in range(n):
            v = lights[i]
            if v > 0:
                diff[max(0, i - v)] += 1
                diff[min(n, i + v + 1)] -= 1
        diff[n] += 1
        is_lit = 0
        length = 0
        ans = 0
        for i in range(n + 1):
            is_lit += diff[i]
            if is_lit > 0:
                ans += (length + 2) // 3
                length = 0
            else:
                length += 1
        return ans
"""

# day 69 pow(x n)
"""
class Solution(object):
    def myPow(self, x, n):
        def calc_power(x, n):
            if x == 0:
                return 0
            if n == 0:
                return 1
            res = calc_power(x, n // 2)
            res = res * res
            if n % 2 == 1:
                return res * x
            return res
        ans = calc_power(x, abs(n))
        if n >= 0:
            return ans
        return 1 / ans 
"""

# day 70 unique paths
"""
class Solution(object):
    def uniquePaths(self, m, n):
        dp = [[0 for c in range(n)] for r in range(m)]
        for c in range(n): dp[0][c] = 1
        for r in range(m): dp [r][0] = 1
        for r in range(1, m):
            for c in range(1, n):
                dp[r][c] = dp[r-1][c] + dp[r][c-1]
        return dp[-1][-1]
"""

# day 70 Basic calculator
"""
class Solution(object):
    def calculate(self, s):
        cur = res = 0
        sign = 1
        stack = []
        for char in s:
            if char.isdigit():
                cur = cur * 10 + int(char)
            elif char in ['+', '-']:
                res += sign * cur
                sign = 1 if char == '+' else -1
                cur = 0
            elif char == "(":
                stack.append(res)
                stack.append(sign)
                sign = 1
                res = 0
            elif char == ")":
                res += sign * cur
                res *= stack.pop()
                res += stack.pop()
                cur = 0
        return res + sign * cur
"""

# day 71 Kth distinct string in an array
"""
class Solution(object):
    def kthDistinct(self, arr, k):
        dict = {}
        for s in arr:
            if s in dict:
                dict[s] += 1
            else:
                dict[s] = 1
        c = 0
        for v in arr:
            if dict[v] == 1:
                c += 1
                if c == k:
                    return v
        return ''
"""

# day 71 Construct the rectangle
"""
from math import inf
class Solution(object):
    def constructRectangle(self, area):
        mn = float('inf')
        a = [area, 1]
        for width in range(1, int(area**0.5) + 1):
            length = area // width
            if area % width == 0 and length >= width:
                if length - width < mn:
                    a[0] = length
                    a[1] = width
                    mn = length - width
        return a
"""

# day 72 Find Center of star graph
"""
class Solution(object):
    def findCenter(self, edges):
        edge0 = edges[0]
        edge1 = edges[1]
        return edge0[0] if edge0[0] in edge1 else edge0[1]
"""

# day 72 Different ways to add parenthesis
"""
class Solution(object):
    def diffWaysToCompute(self, expression):
        if expression.isdigit():
            return [int(expression)]
        result = []
        for i, char in enumerate(expression):
            if char in "+-*":
                left = self.diffWaysToCompute(expression[:i])
                right = self.diffWaysToCompute(expression[i+1:])
                for l in left:
                    for r in right:
                        if char == '+':
                            result.append(l+r)
                        elif char == '-':
                            result.append(l-r)
                        elif char == '*':
                            result.append(l*r)
        return result
"""

# day 73 First bad version
"""
class Solution(object):
    def firstBadVersion(self, n):
        left, right = 1, n
        while (left < right):
            mid = (left + right) // 2
            if (isBadVersion(mid)):
                right = mid
            else:
                left = mid + 1
        return left
"""

# day 73 Second largest digit in a string
class Solution(object):
    def secondHigest(self, s):
        count_s = -1
        count_t = -1
        for char in s:
            if char.isdigit():
                digit = int(char)
                if digit > count_s:
                    count_t = count_s
                    count_s = digit
                elif digit > count_t and digit < count_s:
                    count_t = digit
        if count_t == -1:
            return -1
        else:
            return count_t