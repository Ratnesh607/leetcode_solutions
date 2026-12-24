class Solution:
    def checkTwoChessboards(self, coordinate1: str, coordinate2: str) -> bool:
        x1 = ord(coordinate1[0]) - ord("a") + 1
        x2 = ord(coordinate2[0]) - ord("a") + 1

        y1 = ord(coordinate1[1]) - ord("0")
        y2 = ord(coordinate2[1]) - ord("0")

        if (x1 % 2 and y1 % 2) or (not x1 % 2 and not y1 % 2):
            if (x2 % 2 and y2 % 2) or (not x2 % 2 and not y2 % 2):
                return True

            return False

        if (x1 % 2 and not y1 % 2) or (not x1 % 2 and y1 % 2):
            if (x2 % 2 and not y2 % 2) or (not x2 % 2 and y2 % 2):
                return True

            return False 

        