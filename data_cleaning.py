import pandas as pd

df = pd.read_csv("glassdoor_jobs.csv")
df = df[df['Salary Estimate'] != '-1']
df['hourly'] = df['Salary Estimate'].apply(lambda x: 1 if 'per hour' in x.lower() else 0)
df['employer_provided'] = df['Salary Estimate'].apply(lambda x : 1 if 'employer provided' in x.lower() else 0)
salary = df['Salary Estimate'].apply(lambda x: x.split('(')[0])
minus_kd = salary.apply(lambda x: x.replace('K','').replace('$',''))

min_hr = minus_kd.apply(lambda x : x.lower().replace('per hour','').replace('employer provided salary',''))

df['min_salary'] = min_hr.apply(lambda x : int(x.split('-')[0]))
df['max_salary'] = min_hr.apply(lambda x : int(x.split('-')[1]))
df['avg_salary'] = (df['min_salary'] + df['max_salary'])/2

df['company_txt'] = df.apply(lambda x : x['Company Name'] if x['rating'] <0 else x['Company Name'][:-3], axis =1)  # doing this on rows

df['job_state'] = df['Location'].apply(lambda x : x.split(',')[1])
