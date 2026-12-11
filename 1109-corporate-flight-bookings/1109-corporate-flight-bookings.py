class Solution:
    def corpFlightBookings(self, bookings: list[list[int]], n: int) -> list[int]:
        answer=[0]*n
        for start,last,seats in bookings:
            answer[start-1]+=seats
            if last<n:
                answer[last]-=seats
        for i in range(1,len(answer)):
            answer[i]+=answer[i-1]
        return answer