class Solution:
    def numBusesToDestination(self, routes: List[List[int]], source: int, target: int) -> int:
        if source == target: 
            return 0 

        #step1: build graph 
        stopToBus = defaultdict(list)

        for bus in range(len(routes)): 
            for stops in routes[bus]: 
                stopToBus[stops].append(bus)

        #step2: BFS
        queue = deque([source])

        visitedStop = set([source])
        visitedBus = set()
        count = 0 

        while queue: 

            size = len(queue)
            count += 1

            for _ in range(size): 
                currStop = queue.popleft()


                # 当前站可以坐哪些公交车
                for bus in stopToBus[currStop]: 
                    if bus in visitedBus: 
                        continue 
                    
                    visitedBus.add(bus)

                    # 这辆公交车可以到哪些站
                    for nextStop in routes[bus]: 
                        if nextStop == target: 
                            return count

                        if nextStop in visitedStop: 
                            continue 

                        visitedStop.add(nextStop)
                        queue.append(nextStop)

        return -1