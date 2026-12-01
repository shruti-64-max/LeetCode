class Solution(object):
    def toHex(self, num):
        """
        :type num: int
        :rtype: str
        """
        if num==0:
            return "0"
        num = num & 0xFFFFFFFF
        hexa="0123456789abcdef"
        ans=""
        while num>0:
            rem=num%16
            ans+=hexa[rem]
            num=num//16
        return ans[::-1]
        