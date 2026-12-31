class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = []
        for pos, v in zip(position, speed):
            cars.append( (pos, v) )
        
        cars.sort(reverse=True)
        
        time = []
        for pos, v in cars:
            cur_time = (target - pos) / v
            if not time:
                time.append(cur_time)
                continue
            top = time[-1]
            if  cur_time > top:
                time.append(cur_time)

        return len(time)