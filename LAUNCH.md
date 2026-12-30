# Public launch checklist

1. Confirm the license and copyright holder before publication. Check the repository name is available. Publish the extracted folder contents at the root of a public GitHub repository.
2. Verify CI and test privately with an expanded arm plus gripper URDF. Record the simulator version and whether the importer agrees. Publish only a minimal example you have permission to share.
3. Open individual starter issues from CONTRIBUTING.md. Label approachable ones good first issue. Invite ROS study groups and robotics labs to reproduce the demo and suggest missing checks.
4. Review useful contributions on their merits. Keep a public changelog documenting fixes, limitations and downstream users who consent to be named. Do not manufacture activity or split trivial changes to inflate counts.
5. Before applying check https://claude.com/contact-sales/claude-for-oss for current terms. For community evidence, review merged PRs from the previous 12 months, deduplicate external authors and exclude bots and your own accounts. Link representative PRs and independently verifiable adoption.

## Invitation draft

I built JointScout to catch common URDF mistakes before simulator import. The broken gripper example takes under a minute to try with Python. Would you test it on an expanded model and share a minimal example of anything it misses or flags incorrectly? Please keep private models local.

## Application draft to complete with verified facts

I maintain JointScout, an offline URDF checker for robotics teams. During [dates], [number] distinct external contributors had pull requests merged in [repository URL]. [Link] shows a modeling issue we caught and [link] documents how a user benefited. I plan to use Claude to turn reported import failures into regression tests and review contributions for false positives.
