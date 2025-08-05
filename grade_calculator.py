hw = 97

highest_midterm = 100
middle_midterm = 95
lowest_midterm = 91

final = 90


hw_weighted = hw * 0.15
midterm1_weighted = highest_midterm * 0.25
midterm2_weighted = middle_midterm * 0.20
midterm3_weighted = lowest_midterm * 0.10
final_weighted = final * 0.30

def lowest_score_required_for_grade(grade):
    score_so_far = midterm1_weighted + midterm2_weighted + midterm3_weighted + hw_weighted
    final_grade_weighted = grade - score_so_far
    final_grade_unweighted = final_grade_weighted / 0.3
    return final_grade_unweighted

def final_grade():
    return hw_weighted + midterm1_weighted + midterm2_weighted + midterm3_weighted + final_weighted

print(final_grade())