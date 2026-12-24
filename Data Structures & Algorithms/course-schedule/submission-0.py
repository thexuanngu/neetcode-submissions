class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # track free courses available to take
        need = [0] * numCourses
        dependents = defaultdict(list)   

        for course, prereq in prerequisites:
            dependents[prereq].append(course)
            need[course] += 1

        ready = [c for c in range(numCourses) if need[c] == 0]
        taken = 0

        while ready:
            c = ready.pop()
            taken += 1
            for d in dependents[c]:
                need[d] -= 1
                if need[d] == 0:
                    ready.append(d)

        return taken == numCourses