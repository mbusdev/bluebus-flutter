# Note: env variable GH_TOKEN has the github token
import json
import os
import subprocess
import random
import requests
import datetime

lead_reviewers = [
    {"firstname": "Isaac", "lastname": "Wheeler", "github": "iswheeler"},
    {"firstname": "Matthew", "lastname": "Jia", "github": "TheStaticBits"},
    {"firstname": "Ishan", "lastname": "Kumar", "github": "i-kumar"},
    {"firstname": "Harvey", "lastname": "Kyollnen", "github": "kurz3m3"},
]
# TODO: fill in the "______" usernames and the empty last names
general_reviewers = [
    {"firstname": "Allen", "lastname": "Guo", "github": "Pronkle"},
    {"firstname": "Amanze", "lastname": "Aguwa", "github": "Nnanyere"},
    {"firstname": "Annie", "lastname": "", "github": "anniecxie"},
    {"firstname": "Daniel", "lastname": "Buzdugan", "github": "danidoiboy"},
    {"firstname": "Eddie", "lastname": "", "github": "Eddieqqm"},  # unverified guess
    {"firstname": "Gustavo", "lastname": "Rodriguez", "github": "gusrod-coder"},
    # {"firstname": "Joaquim", "lastname": "", "github": "______"},
    # {"firstname": "Shenzhi", "lastname": "", "github": "______"},
    {"firstname": "Swati", "lastname": "Sahu", "github": "sahusw"},
    {"firstname": "Yumeng", "lastname": "Wei", "github": "yumengwei88"},
]

github = json.loads(os.environ["GITHUB_CONTEXT"])
GH_TOKEN = os.environ["GH_TOKEN"]

author = github["event"]["pull_request"]["user"]["login"]
lead_reviewers_filtered = [entry for entry in lead_reviewers if entry["github"] != author]
general_reviewers_filtered = [entry for entry in general_reviewers if entry["github"] != author]

# gh api --method POST \
#             repos/${{ github.repository }}/pulls/${{ github.event.pull_request.number }}/requested_reviewers \
#             -f 'reviewers[]=octocat' \
#             -f 'reviewers[]=monalisa'



reviewers = [random.choice(lead_reviewers_filtered), random.choice(general_reviewers_filtered)]

reviewers_args = [reviewer["github"] for reviewer in reviewers]
print(f"Reviewers args is {reviewers_args}")

# HACK: For whatever reason Github was only adding the first reviewer in the reviewers list to the PR, so we need two requests to add both. Apparently that's a Github free tier limitation
requests.post(f"https://api.github.com/repos/{github["repository"]}/pulls/{github["event"]["pull_request"]["number"]}/requested_reviewers", headers={
    'Authorization': f"token {GH_TOKEN}",
}, json={
    "reviewers": [reviewers_args[0]]
})

requests.post(f"https://api.github.com/repos/{github["repository"]}/pulls/{github["event"]["pull_request"]["number"]}/requested_reviewers", headers={
    'Authorization': f"token {GH_TOKEN}",
}, json={
    "reviewers": [reviewers_args[1]]
})

# print(f"Response text: {r.text}")

# {"reviewers":["octocat","hubot","other_user"],"team_reviewers":["justice-league"]}



# Use GitHub API to create a comment on the PR
#         PR_NUMBER=${{ github.event.pull_request.number }}
#         COMMENT="Your checklist comment here"
#         GITHUB_TOKEN=${{ secrets.GITHUB_TOKEN }}
#         COMMENT_URL="https://api.github.com/repos/${{ github.repository }}/issues/${PR_NUMBER}/comments"
#
#         curl -s -H "Authorization: token ${GITHUB_TOKEN}" -X POST $COMMENT_URL -d "{\"body\":\"$COMMENT\"}"

expire_date = datetime.datetime.today() + datetime.timedelta(days=14)


r = requests.post(f"https://api.github.com/repos/{github["repository"]}/issues/{github["event"]["pull_request"]["number"]}/comments", headers={
    'Authorization': f"token {GH_TOKEN}",
}, json={
"body": f"""Thank you for your pull request!

> [!NOTE]
> This pull request will expire **14 days from now**, on **{expire_date.strftime("%B %-d, %Y")}**. If it hasn't been merged by then, it will be automatically closed and you'll need to make a new PR.

## Reviewers
The following reviewers have been automatically assigned:
<table>

<tr>
    <td><img src="https://github.com/{reviewers[0]["github"]}.png" width="40" align="center"></td>
    <td><b>{reviewers[0]["firstname"]} {reviewers[0]["lastname"]}</b></td>
    <td>@{reviewers[0]["github"]}</td>
</tr>
<tr>
    <td><img src="https://github.com/{reviewers[1]["github"]}.png" width="40"></td>
    <td><b>{reviewers[1]["firstname"]} {reviewers[1]["lastname"]}</b></td>
    <td>@{reviewers[1]["github"]}</td>
</tr>
</table>


## Instructions for Reviewers
Please complete your initial reviews within **3 days** of the PR's creation date.
Here are some things to check for in your reviews
* Make sure all checks pass (all tests should show a green checkmark)
* Review the code in the "Files changed" tab
    * Are the changes organized well? Are they clear and understandable?
    * Do you notice any extraneous or unnecessary edits?
    * Do the code changes reflect the PR description?
* If the PR changes app code (most do), run the app in an emulator and test out the feature. Consider:
    * Does the feature work well? Are there any bugs?
    * Are there any UI elements that are hard to read or need fixing?
    * Does everything else in the app still work? Has this change broken anything else?
    * Does the app still perform well? Are there any slowdowns or hiccups?

Write your review as a new comment and suggest changes as appropriate.

## Post-Review
Once the reviewers have looked at your PR and you've fixed any outstanding issues, you're ready to merge! **Please choose 'Squash and Merge' when you merge.** Thank you!"""
})

print(f"Response text: {r.text}")

# Thank you for your pull request!
#
# > [!NOTE]
# > This pull request will expire **14 days from now**, on **Juneuary 155, 2026**. If it hasn't been merged by then, it will be automatically closed and you'll need to make a new PR.
#
# ## Reviewers
# The following reviewers have been automatically assigned:
# <table>
#
# <tr>
#     <td><img src="https://avatars.githubusercontent.com/u/22535264?v=4" width="40" align="center"></td>
#     <td><b>Isaac Wheeler</b></td>
#     <td>@iswheeler</td>
# </tr>
# <tr>
#     <td><img src="https://avatars.githubusercontent.com/u/22535264?v=4" width="40"></td>
#     <td><b>Ishan Kumar</b></td>
#     <td>@i-kumar</td>
# </tr>
# </table>
#
#
# ## Instructions for Reviewers
# Please complete your initial reviews within **3 days** of the PR's creation date.
# Here are some things to check for in your reviews
# * Make sure all checks pass (all tests should show a green checkmark)
# * Review the code in the "Files changed" tab
#     * Are the changes organized well? Are they clear and understandable?
#     * Do you notice any extraneous or unnecessary edits?
#     * Do the code changes reflect the PR description?
# * If the PR changes app code (most do), run the app in an emulator and test out the feature. Consider:
#     * Does the feature work well? Are there any bugs?
#     * Are there any UI elements that are hard to read or need fixing?
#     * Does everything else in the app still work? Has this change broken anything else?
#     * Does the app still perform well? Are there any slowdowns or hiccups?
#
# Write your review as a new comment and suggest changes as appropriate.
#
# ## Post-Review
# Once the reviewers have looked at your PR and you've fixed any outstanding issues, you're ready to merge! **Please choose 'Squash and Merge' when you merge.** Thank you!
