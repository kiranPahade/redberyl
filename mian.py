def breach_runs(values, threshold, min_length):
    runs = []
    start = -1

    for i in range(len(values)):
        if values[i] > threshold:
            if start == -1:
                start = i
        else:
            if start != -1:
                if i - start >= min_length:
                    runs.append((start, i - 1))
                start = -1

    if start != -1 and len(values) - start >= min_length:
        runs.append((start, len(values) - 1))

    return runs
d = breach_runs()
