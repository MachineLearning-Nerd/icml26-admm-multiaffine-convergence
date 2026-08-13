# Branch audit

## Original state

| Branch | Role | State |
|---|---|---|
| master | Legacy snapshot | One initial commit; no orx or orx-* branches |
| main | Clean publication branch | Target branch after documentation and attribution cleanup |

The original commit was:

~~~text
abf226686116f66814d4789178dca1320162282e
MyBVUgacQ9 ADMM multi-affine convergence — 6/6 (clean-room numpy, CPU)
~~~

It used DineshAI <dinesh.ai.bot@gmail.com> as author and committer and included a Claude co-author trailer. The published history will be rewritten so reachable commits use the GitHub identity for MachineLearning-Nerd and do not retain that trailer. The old master branch will be removed after main becomes the default branch.

## Final published state

The remote migration was read back at main tip:

~~~text
40dc2ca4879a593ab905d8a4b61f9006e26f775e
~~~

The repository then passed the following final-state checks:

- repository name and description match the README;
- main is the default and sole branch;
- README and publication gate are present on the remote;
- local main equals origin/main;
- every reachable commit has MachineLearning-Nerd author and committer identity;
- no reachable commit contains the inherited Claude trailer.
