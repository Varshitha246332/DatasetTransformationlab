import pandas as pd
df=pd.read_csv('day02_usage.csv')
chat=df['Chat'].to_numpy()
video=df['Video'].to_numpy()
study=df['Study'].to_numpy()
games=df['Games'].to_numpy()
print(len(video))
app_totals={
    'Chat1':chat.sum(),
    'Video1':video.sum(),
    'Study1':study.sum(),
    'Games1':games.sum()
}
for key in app_totals:
    print(f"{key}:{app_totals.get(key)}")
    print(f"{round(app_totals.get(key)/30,1)}")
new_array=study-games
print(new_array.argmax())
print(new_array.argmin())