UserOrg Module: MVP User Stories

Scope: Internal use only. Each user belongs to one department.

Roles: ADMIN manages the department. REVIEWER and MEMBER have view access. Operators create departments using a script.

User Stories

US1.1 Log in
As a user, I want to log in with my email and password, so that I can access my department.

Valid credentials grant access with the assigned role.
All invalid credentials return the same error message.
Login is blocked for 15 minutes after 5 consecutive failed attempts.

US1.2 Change password
As a user, I want to change my password, so that only I know it.

The correct current password is required.
The new password must contain at least 8 characters.

US2.1 Create a department
As an operator, I want to create a department with its first ADMIN, so that it can manage itself.

The department, ADMIN and default quota are created together, or nothing is saved.
Public registration is disabled.

US2.2 Create a member account
As an ADMIN, I want to create an account with a role, so that a new member can start working.

The new member can log in with the assigned role.
Invalid data or an email already in use is rejected.

US2.3 Change a member's role
As an ADMIN, I want to change a member's role, so that their permissions match their work.

The department always has at least one ADMIN.
A demoted ADMIN loses admin access immediately.

US2.4 Remove a member
As an ADMIN, I want to remove a member, so that former members lose access.

The last ADMIN cannot be removed.
A removed ADMIN loses admin access immediately.
The member's GitHub and Atlassian connections are disconnected.

US2.5 View department members
As a department member, I want to view the member list, so that I know whom to contact.

Names, emails and roles are displayed. Passwords are never returned.

US3.1 View the quota
As a department member, I want to view the quota, so that I know the job limits.

The concurrent and monthly job limits are displayed.

US3.2 Update the quota
As an ADMIN, I want to update the quota, so that it fits the department's workload.

Limits must be whole numbers of 1 or greater.
Invalid requests leave the current quota unchanged.

Applies to all stories: Users can access only their own department. Only ADMINs can manage members, roles and quotas.

Implementation Notes
Verify permissions on the server for every request.
For admin actions, check the current role in the database, not only the token.
Use transactions and locking when changing roles or removing members.
Take the department from the token, never from client input.
Hash passwords, and never log passwords or tokens.
Test valid requests, invalid data, unauthorized access and concurrent role changes.
Accepted Risks (pending team approval)
Removed members keep non-admin access for up to 8 hours. Accepted because the system is internal and admin access is revoked immediately.
Existing sessions remain active after a password change until the token expires. Accepted because the old password cannot start a new session.
ADMINs can raise their quota without a limit. Accepted because ADMINs are trusted internal users
