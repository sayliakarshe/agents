def find_min_cost(timeAvl, startTime, endTime, profit):
    # profit param is actually cost (per main block)
    if timeAvl == 0:
        return 0

    jobs = list(zip(startTime, endTime, profit))

    INF = float('inf')
    # dp[t] = min cost to cover interval [0, t]
    dp = [INF] * (timeAvl + 1)
    dp[0] = 0

    for t in range(timeAvl + 1):
        if dp[t] == INF:
            continue
        for s, e, c in jobs:
            # use interval [s, e] if it starts within current coverage
            # and ends within timeAvl; extends coverage from t to e
            if s <= t and e <= timeAvl:
                dp[e] = min(dp[e], dp[t] + c)

    return dp[timeAvl] if dp[timeAvl] != INF else -1


if __name__ == "__main__":

    fptr = open("output.txt", "w")
    timeAvl = int(input().strip())
    start_time_count = int(input().strip())
    startTime = []
    for _ in range(start_time_count):
        startTime_item = int(input().strip())
        startTime.append(startTime_item)
    end_time_count = int(input().strip())
    endTime = []
    for _ in range(end_time_count):
        endTime_item = int(input().strip())
        endTime.append(endTime_item)
    cost_count = int(input().strip())
    cost = []
    for _ in range(cost_count):
        cost_item = int(input().strip())
        cost.append(cost_item)
    result = find_min_cost(timeAvl, startTime, endTime, cost)
    fptr.write(str(result) + "\n")
    fptr.close()
    
    