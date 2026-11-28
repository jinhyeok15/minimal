# Issue writing rules

Apply when an agent opens a GitHub issue. There are three kinds of issues: decision issues, measurement issues and pending approval issues.

## Reader and sentences

The reader is a developer new to the project. The language of the text follows the language of text in `github.md`.

- Write so that the issue alone tells what must be decided or approved.
- Explain technical terms the first time they appear.
- Put one message in one sentence. Write conditions and numbers instead of vague expressions such as "in some cases".
- Never invent numbers, names or locations you have not checked.
- When writing in Korean, use the 해요체 style.
- Do not write conclusions or recommendations. Write only the options and their impact.

## Title

Write what must be decided or approved in one line. Do not put the priority in the title; attach it as a label.

## Body

The first line is the author marker (`github.md`, author marker). Group decision items on the same topic into one issue, and write them as a checklist under "What needs to be decided?".

Decision issue (P1, P2):

```markdown
(<author>)
## What needs to be decided?
<The situation in 2–3 sentences. Explain terms so that a first-time reader understands>

## Why does it need deciding?
<What happens if it is not decided. Write it with conditions and numbers>

## Options
| Option | What changes | Impact |
|---|---|---|

## More
- Related PR: #<number>
- Review thread: <URL>
```

Measurement issue (P2, an item that needs verification or measurement): write the two sections below instead of "Options".

```markdown
## How do I check it?
<The command or procedure to run, and where to look in the result>

## What to decide from the result
<The ways you can choose if a problem shows up, and their impact>
```

Pending approval issue (an execution task whose lack of approval blocks later work):

```markdown
(<author>)
## What needs approval?
<The task to run and its target>

## What happens without approval?
<The later work that is blocked>

## What happens on approval
<The command or procedure to run>
```

## Labels

| Kind | Labels |
|---|---|
| Decision issue, measurement issue | The priority label of `priority.md`, and type labels that exist in the repository |
| Pending approval issue | `pending-approval`. Do not attach a priority label |

## Links

- Set the feature (Milestone) of the PR the decision item came from on the issue, and add the issue to the Project (`github.md`, features and the Project).
- Before opening it, look for an open issue with the same content that the agent account opened (`github.md`, comment authors and trust). If there is one, do not open a new one; add the items and their sources to that issue as a comment.

```bash
# Repository ID and label IDs
gh api graphql -f query='query($o:String!,$r:String!){repository(owner:$o,name:$r){id labels(first:100){nodes{id name}}}}' -F o=<owner> -F r=<repo>

# Create the issue
gh api graphql -f query='mutation($repo:ID!,$title:String!,$body:String!,$labels:[ID!]){createIssue(input:{repositoryId:$repo,title:$title,body:$body,labelIds:$labels}){issue{id number url}}}' -F repo=<repository ID> -F title=<title> -F body=@<body file> -F 'labels[]=<label ID>'
```

Use the commands in `github.md` to set the feature and add the issue to the Project.
