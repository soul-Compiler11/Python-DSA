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