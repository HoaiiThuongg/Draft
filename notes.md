User Stories: UserOrg Module

Goal: Manage accounts, departments (orgs), permissions and usage quotas.

Roles: Operator, ADMIN, MEMBER, REVIEWER. "Department member" means anyone in the department, whatever their role.

1. Accounts

US1.1 Log in (Must, needs changes)
As a user, I want to log in with my email and password, so that I can work in my department.

Valid credentials give access with the correct role.
A wrong email and a wrong password show the same message.
Repeated failed attempts are temporarily blocked.

US1.2 Set my own password (Must, new)
As a user, I want to set my own password, so that whoever created my account does not know it.

A temporary password must be changed at first login.
The new password has at least 8 characters.
The old password stops working after the change.

US1.3 Log out (Must, new)
As a user, I want to log out, so that others on a shared computer cannot use my account.

The old session loses admin access immediately, and all other access within 15 minutes.
Sessions on other devices are not affected.

US1.4 Reset a member's password (Should, new)
As an ADMIN, I want to issue a temporary password to a member who forgot theirs, so that they can continue working.

It only works for members of the ADMIN's own department.
The member must change the password at next login.
2. Departments and members

US2.1 Create a department (Must, needs changes)
As an operator, I want to create a department with its first ADMIN, so that the department can manage itself.

The department, ADMIN and default quota are created together, or nothing is saved.
A duplicate email is rejected.
Only operators can create departments.

US2.2 Create a member account (Must, needs changes)
As an ADMIN, I want to create an account with a role, so that a new member can start working.

The new member receives a temporary password.
An email that belongs to another department is rejected without revealing any details.

US2.3 Change a member's role (Must, needs changes)
As an ADMIN, I want to change a member's role, so that their permissions match their work.

The department always keeps at least one ADMIN, even with simultaneous requests.
A demoted ADMIN loses admin access immediately.

US2.4 Remove a member (Must, needs changes)
As an ADMIN, I want to remove a member, so that people who have left can no longer access our data.

The last ADMIN cannot be removed.
The removed member loses admin access immediately, and all other access within 15 minutes.
Their GitHub and Atlassian connections are disconnected.

US2.5 View my department (Must, done)
As a department member, I want to see my department and its members, so that I know who to contact.

Names, emails and roles are shown.
Other departments are not accessible.
3. Quotas

US3.1 View the quota (Must, done)
As a department member, I want to view our quota, so that I know our job limits.

The maximum concurrent jobs and monthly jobs are shown.

US3.2 Set a department quota (Must, needs changes)
As an operator, I want to set a quota for each department, so that resources are shared fairly.

If a value is missing, the update is rejected and the current quota is kept.
ADMINs cannot increase their own quota.
Running jobs are not stopped.
4. Audit

US4.1 View the change log (Should, new)
As an ADMIN, I want to see who changed members, roles or quotas, so that I can investigate incidents.

Each entry shows who made the change, the old and new values, and the time.
Passwords and tokens are never logged.
General rules
Users who are not logged in or lack permission are denied access.
Data from other departments is always reported as not found.
Out of scope for MVP
Personal profile
Email invitations
Membership in multiple departments
GPU usage reporting
Open decisions
Should operators set quotas instead of ADMINs?
Should token lifetime be reduced from 8 hours to a maximum of 15 minutes?
Should public sign-up be removed and an operator role added?