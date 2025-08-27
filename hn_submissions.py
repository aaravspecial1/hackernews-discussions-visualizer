from operator import itemgetter
import requests
import plotly.express as px
url="https://hacker-news.firebaseio.com/v0/topstories.json"
r=requests.get(url)
print(f" Status : {r.status_code}")
submission_ids=r.json()
submission_dicts=[]
for submission_id in submission_ids[:5]:
    url=f"https://hacker-news.firebaseio.com/v0/item/{submission_id}.json"
    r=requests.get(url)
    # print(f'{submission_id}\tstatus: {r.status_code}')
    response_dict=r.json()

    submission_dict={
        'title': response_dict['title'],
        'hn_link' : f"https://hacker-news.firebaseio.com/v0/item/{submission_id}.json",
        'comments' : response_dict['descendants'],
    }
    submission_dicts.append(submission_dict)
submission_dicts=sorted(submission_dicts,key=itemgetter('comments'),reverse=True)
# for submission_dict in submission_dicts:
#     print(f"\nTitle: {submission_dict['title']}")
#     print(f"Discussion Link: {submission_dict['hn_link']}")
#     print(f"Comments: {submission_dict['comments']}")
titles=[ f['title'] for f in submission_dicts ]
comments=[f['comments']for f in submission_dicts]
title="Most Popular Discussions on Hacker News"
labels={'x': 'Topics', 'y':'Activity'}
short_titles=[t if len(t)<30 else t[:27]+"..." for t in titles]
hover_texts = [f"<b>{f['title']}</b><br>Comments: {f['comments']}<br><a href='{f['hn_link']}'>Link</a>" 
               for f in submission_dicts]
fig=px.bar(x=short_titles,y=comments,title=title,labels=labels,color_discrete_sequence=['pink'],
           color=comments
           
           )
fig.update_traces(hovertemplate="%{customdata}")
fig.update_traces(customdata=hover_texts)
fig.update_layout(xaxis_tickangle=-45)
fig.update_traces(text=comments, textposition='outside')
fig.show()