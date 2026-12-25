UserOrg Module: MVP User Stories

1. Overview

Purpose: This document defines the MVP scope of the UserOrg module, which manages user accounts, departments, role-based permissions and usage quotas.

Assumptions

The system is used internally only.
Each user belongs to exactly one department.

Roles

Operator: Provisions departments through an administrative script. This is not an application role.
ADMIN: Manages members, roles and quotas within their own department.
REVIEWER: Has MEMBER permissions and may approve jobs in the Project module.
MEMBER: Views department and quota information and manages their own password. 2. User Stories
2.1 Accounts

US1.1 Log in
As a user, I want to log in with my email and password, so that I can access my department.

Acceptance criteria:

Valid credentials grant access with the user's assigned role.
An unknown email and an incorrect password return the same error message.
After 5 consecutive failed attempts for the same email, login is blocked for 15 minutes.
A user who does not belong to a department is denied access.

US1.2 Change password
As a user, I want to change my password, so that only I know my credentials.

Acceptance criteria:

The correct current password is required.
The new password must contain at least 8 characters.
If the current password is incorrect or the new password is invalid, the password remains unchanged.
After the change, the previous password can no longer be used to log in.
2.2 Departments and Members

US2.1 Create a department
As an operator, I want to create a department with its first ADMIN, so that the department can manage itself.

Acceptance criteria:

The department, its first ADMIN and the default quota are created together. If any step fails, no data is saved.
An email address that is already in use is rejected.
Public registration is disabled.

US2.2 Create a member account
As an ADMIN, I want to create an account with an assigned role, so that a new member can start working.

Acceptance criteria:

The account is created in the ADMIN's own department, and the new member can log in.
An email address that is already in use is rejected without disclosing the associated department.
Requests with a missing or invalid email, name, password or role are rejected, and no account is created.
Users who are not ADMINs cannot create accounts.

US2.3 Change a member's role
As an ADMIN, I want to change a member's role, so that their permissions match their responsibilities.

Acceptance criteria:

The new role must be ADMIN, REVIEWER or MEMBER. Any other value is rejected.
The department retains at least one ADMIN at all times, including when requests are processed concurrently.
A demoted ADMIN loses administrative access immediately.
Users who are not ADMINs cannot change roles.
An ADMIN cannot change the role of a member of another department.

US2.4 Remove a member
As an ADMIN, I want to remove a member, so that former members can no longer access department data.

Acceptance criteria:

The last ADMIN of a department cannot be removed, including when requests are processed concurrently.
A removed ADMIN loses administrative access immediately and cannot restore their own membership.
The removed member's GitHub and Atlassian connections are disconnected.
Any remaining non-administrative access ends when the current token expires (see AR-1).
Users who are not ADMINs cannot remove members.
An ADMIN cannot remove a member of another department.

US2.5 View department members
As a department member, I want to view the members of my department, so that I know whom to contact.

Acceptance criteria:

The name, email address and role of each member are displayed.
Password data is never returned.
Information about other departments is not accessible.
2.3 Quotas

US3.1 View the department quota
As a department member, I want to view the department quota, so that I understand the applicable job limits.

Acceptance criteria:

The concurrent job limit and the monthly job limit are displayed.
The quotas of other departments are not accessible.

US3.2 Update the department quota
As an ADMIN, I want to update the department quota, so that it reflects the department's workload.

Acceptance criteria:

Both limits must be whole numbers of 1 or greater.
Requests with missing or invalid values are rejected, and the existing quota remains unchanged.
An ADMIN can update only the quota of their own department.
Users who are not ADMINs cannot update the quota. 3. Implementation Notes

The following requirements are mandatory.

IN-1 Server-side authorization: Permissions must be verified on the server for every request. Authorization logic should be centralized.
IN-2 Current role verification: Administrative operations must verify the user's current role in the database and must not rely solely on token claims.
IN-3 ADMIN retention: Role changes and member removals must use a database transaction with appropriate locking.
IN-4 Department isolation: The department must be derived from the authenticated token, never from client input. All queries must be scoped to that department.
IN-5 Credential protection: Passwords must be stored as secure hashes. Passwords and tokens must never be logged.
IN-6 Configuration: Token lifetime, default quotas and login attempt limits must be configurable. 4. Testing Requirements
Each user story must be covered by tests for successful requests, invalid input where applicable, and unauthorized access.
Permissions must be tested for ADMIN, REVIEWER and MEMBER.
Department isolation must be tested with at least two departments.
US2.3 and US2.4 must include concurrent request tests. 5. Accepted Risks for MVP

Status: Proposed, pending team approval.

AR-1 Residual access after member removal

Description: A removed member may retain non-administrative access for up to 8 hours, until the token expires.
Rationale: The system is internal, and administrative access is revoked immediately. Full session revocation requires changes to other modules.
Revisit when: The system is made available to external users.

AR-2 Active sessions after a password change

Description: Existing sessions remain valid until their tokens expire.
Rationale: The previous password cannot be used to start a new session. This risk shares the same technical dependency as AR-1.
Revisit when: Session revocation is implemented.

AR-3 No upper limit on department quotas

Description: An ADMIN can increase their department's quota without a system-defined maximum.
Rationale: ADMINs are trusted internal users, and the current project design allows them to manage quotas.
Revisit when: Departments begin to compete for shared resources.
