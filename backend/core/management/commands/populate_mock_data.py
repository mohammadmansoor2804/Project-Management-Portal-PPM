from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from core.models import Team, Project, Story, Epic, Sprint
import uuid
from datetime import datetime, timedelta

User = get_user_model()

class Command(BaseCommand):
    help = 'Populate database with mock data for development'

    def handle(self, *args, **options):
        self.stdout.write('Creating mock users...')
        
        # Create mock users
        users_data = [
            {
                'id': 'admin-001',
                'username': 'admin',
                'email': 'admin@weintegrity.com',
                'password': 'admin123',
                'first_name': 'Admin',
                'last_name': 'User',
                'role': 'admin',
                'status': 'active',
                'is_staff': True,
                'is_superuser': True,
            },
            {
                'id': 'po-001',
                'username': 'john.doe',
                'email': 'john.doe@weintegrity.com',
                'password': 'password123',
                'first_name': 'John',
                'last_name': 'Doe',
                'role': 'project_owner',
                'status': 'active',
                'phone': '+1-555-0101',
            },
            {
                'id': 'tl-001',
                'username': 'jane.smith',
                'email': 'jane.smith@weintegrity.com',
                'password': 'password123',
                'first_name': 'Jane',
                'last_name': 'Smith',
                'role': 'team_lead',
                'status': 'active',
                'phone': '+1-555-0102',
            },
            {
                'id': 'dev-001',
                'username': 'mike.wilson',
                'email': 'mike.wilson@weintegrity.com',
                'password': 'password123',
                'first_name': 'Mike',
                'last_name': 'Wilson',
                'role': 'developer',
                'status': 'active',
                'phone': '+1-555-0103',
            },
            {
                'id': 'test-001',
                'username': 'sarah.johnson',
                'email': 'sarah.johnson@weintegrity.com',
                'password': 'password123',
                'first_name': 'Sarah',
                'last_name': 'Johnson',
                'role': 'tester',
                'status': 'active',
                'phone': '+1-555-0104',
            }
        ]

        created_users = []
        for user_data in users_data:
            user, created = User.objects.get_or_create(
                id=user_data['id'],
                defaults=user_data
            )
            if created:
                user.set_password(user_data['password'])
                user.save()
                self.stdout.write(f'Created user: {user.username} ({user.email})')
            else:
                self.stdout.write(f'User already exists: {user.username}')
            created_users.append(user)

        self.stdout.write('Creating mock teams...')
        
        # Create mock teams
        teams_data = [
            {
                'id': 'team-001',
                'name': 'Frontend Development Team',
                'leadId': 'tl-001',
                'memberIds': ['tl-001', 'dev-001'],
            },
            {
                'id': 'team-002',
                'name': 'Backend Development Team',
                'leadId': 'tl-001',
                'memberIds': ['tl-001', 'dev-001'],
            },
            {
                'id': 'team-003',
                'name': 'QA Testing Team',
                'leadId': 'test-001',
                'memberIds': ['test-001'],
            }
        ]

        for team_data in teams_data:
            team, created = Team.objects.get_or_create(
                id=team_data['id'],
                defaults=team_data
            )
            if created:
                self.stdout.write(f'Created team: {team.name}')
            else:
                self.stdout.write(f'Team already exists: {team.name}')

        self.stdout.write('Creating mock projects...')
        
        # Create mock projects
        today = datetime.now()
        start_date = today.strftime('%Y-%m-%d')
        end_date = (today + timedelta(days=90)).strftime('%Y-%m-%d')
        
        projects_data = [
            {
                'id': 'proj-001',
                'name': 'WeIntegrity Project Management System',
                'ownerId': 'po-001',
                'startDate': start_date,
                'endDate': end_date,
                'description': 'A comprehensive project management system for tracking teams, projects, and stories.',
                'memberIds': ['po-001', 'tl-001', 'dev-001', 'test-001'],
                'status': 'In Progress',
            },
            {
                'id': 'proj-002',
                'name': 'Mobile App Development',
                'ownerId': 'po-001',
                'startDate': start_date,
                'endDate': end_date,
                'description': 'Development of mobile application for project management.',
                'memberIds': ['po-001', 'dev-001'],
                'status': 'Not Started',
            }
        ]

        for project_data in projects_data:
            project, created = Project.objects.get_or_create(
                id=project_data['id'],
                defaults=project_data
            )
            if created:
                self.stdout.write(f'Created project: {project.name}')
            else:
                self.stdout.write(f'Project already exists: {project.name}')

        # Update teams with project IDs
        Team.objects.filter(id='team-001').update(projectId='proj-001')
        Team.objects.filter(id='team-002').update(projectId='proj-001')
        Team.objects.filter(id='team-003').update(projectId='proj-001')

        self.stdout.write('Creating mock epics...')
        
        # Create mock epics
        epics_data = [
            {
                'id': 'epic-001',
                'name': 'User Management System',
                'projectId': 'proj-001',
            },
            {
                'id': 'epic-002',
                'name': 'Project Dashboard',
                'projectId': 'proj-001',
            }
        ]

        for epic_data in epics_data:
            epic, created = Epic.objects.get_or_create(
                id=epic_data['id'],
                defaults=epic_data
            )
            if created:
                self.stdout.write(f'Created epic: {epic.name}')

        self.stdout.write('Creating mock sprints...')
        
        # Create mock sprints
        sprint_start = today.strftime('%Y-%m-%d')
        sprint_end = (today + timedelta(days=14)).strftime('%Y-%m-%d')
        
        sprints_data = [
            {
                'id': 'sprint-001',
                'name': 'Sprint 1 - Foundation',
                'projectId': 'proj-001',
                'startDate': sprint_start,
                'endDate': sprint_end,
            }
        ]

        for sprint_data in sprints_data:
            sprint, created = Sprint.objects.get_or_create(
                id=sprint_data['id'],
                defaults=sprint_data
            )
            if created:
                self.stdout.write(f'Created sprint: {sprint.name}')

        self.stdout.write('Creating mock stories...')
        
        # Create mock stories
        created_on = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        
        stories_data = [
            {
                'id': 'story-001',
                'number': 'WI-001',
                'shortDescription': 'User Login and Authentication',
                'description': 'As a user, I want to be able to login to the system so that I can access my projects and teams.',
                'acceptanceCriteria': '1. User can enter email and password\n2. System validates credentials\n3. User is redirected to dashboard on success\n4. Error message shown on failure',
                'state': 'In Progress',
                'priority': '1 - Critical',
                'type': 'Feature',
                'storyPoints': 8,
                'assignedTeamId': 'team-001',
                'assignedToId': 'dev-001',
                'businessOwnerId': 'po-001',
                'projectId': 'proj-001',
                'epicId': 'epic-001',
                'sprintId': 'sprint-001',
                'plannedStartDate': start_date,
                'plannedEndDate': end_date,
                'progress': 60,
                'createdById': 'po-001',
                'createdOn': created_on,
                'updatedById': 'po-001',
                'updatedOn': created_on,
            },
            {
                'id': 'story-002',
                'number': 'WI-002',
                'shortDescription': 'Project Dashboard View',
                'description': 'As a project owner, I want to see an overview of all my projects so that I can track their progress.',
                'acceptanceCriteria': '1. Display list of projects\n2. Show project status and progress\n3. Allow filtering and sorting\n4. Quick access to project details',
                'state': 'Ready',
                'priority': '2 - High',
                'type': 'Feature',
                'storyPoints': 5,
                'assignedTeamId': 'team-001',
                'businessOwnerId': 'po-001',
                'projectId': 'proj-001',
                'epicId': 'epic-002',
                'sprintId': 'sprint-001',
                'plannedStartDate': start_date,
                'plannedEndDate': end_date,
                'progress': 0,
                'createdById': 'po-001',
                'createdOn': created_on,
                'updatedById': 'po-001',
                'updatedOn': created_on,
            },
            {
                'id': 'story-003',
                'number': 'WI-003',
                'shortDescription': 'Team Management Interface',
                'description': 'As a team lead, I want to manage my team members so that I can assign tasks and track their work.',
                'acceptanceCriteria': '1. View team member list\n2. Add/remove team members\n3. Assign roles and permissions\n4. View member workload',
                'state': 'Draft',
                'priority': '3 - Moderate',
                'type': 'Feature',
                'storyPoints': 13,
                'assignedTeamId': 'team-002',
                'businessOwnerId': 'po-001',
                'projectId': 'proj-001',
                'epicId': 'epic-001',
                'plannedStartDate': start_date,
                'plannedEndDate': end_date,
                'progress': 0,
                'createdById': 'tl-001',
                'createdOn': created_on,
                'updatedById': 'tl-001',
                'updatedOn': created_on,
            }
        ]

        for story_data in stories_data:
            story, created = Story.objects.get_or_create(
                id=story_data['id'],
                defaults=story_data
            )
            if created:
                self.stdout.write(f'Created story: {story.shortDescription}')

        self.stdout.write(
            self.style.SUCCESS('Successfully populated database with mock data!')
        )
        self.stdout.write('\nLogin credentials:')
        self.stdout.write('Admin: admin / admin123')
        self.stdout.write('Project Owner: john.doe / password123')
        self.stdout.write('Team Lead: jane.smith / password123')
        self.stdout.write('Developer: mike.wilson / password123')
        self.stdout.write('Tester: sarah.johnson / password123')