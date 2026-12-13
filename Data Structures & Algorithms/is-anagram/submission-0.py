class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if len(s) != len(t):
            return False

        count = [0]*26

        for i in range(len(s)):
            count[ord(s[i]) - ord('a')] += 1
            count[ord(t[i]) - ord('a')] -= 1

            #这里count相当于一个映射表 比如index 0是指字母a出现的次数



        for val in count:
            if val != 0:
                return False
        return True
        

        """
        但是我们的数组下标是从 0 开始的，而不是从 97 开始的。

所以需要减去 ord('a')。
字母	ord(字母)	减去 ord('a')	数组 index
a	    97	        97 - 97	        0
b	    98	        98 - 97	        1
c	    99	        99 - 97	        2
d	    100	        100 - 97	    3
z	    122	        122 - 97	    25


        """