
import json
from pathlib import Path

from django.conf import settings
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt

from .models import Reporter, Issue, CriticalIssue, LowPriorityIssue


def get_file_path(filename):
    return Path(settings.BASE_DIR) / filename


def read_data(filename):
    file_path = get_file_path(filename)

    with open(file_path, "r") as file:
        return json.load(file)


def write_data(filename, data):
    file_path = get_file_path(filename)

    with open(file_path, "w") as file:
        json.dump(data, file, indent=4)


@csrf_exempt
def reporters_api(request):

    if request.method == "GET":
        reporters = read_data("reporters.json")

        reporter_id = request.GET.get("id")

        if reporter_id:
            try:
                reporter_id = int(reporter_id)
            except ValueError:
                return JsonResponse(
                    {"error": "Invalid reporter ID"},
                    status=400
                )

            for reporter in reporters:
                if reporter["id"] == reporter_id:
                    return JsonResponse(reporter)

            return JsonResponse(
                {"error": "Reporter not found"},
                status=404
            )

        return JsonResponse(reporters, safe=False)

    if request.method == "POST":
        try:
            data = json.loads(request.body)

            reporter = Reporter(
                data["id"],
                data["name"],
                data["email"],
                data["team"]
            )

            reporter.validate()

            reporters = read_data("reporters.json")

            if any(r["id"] == reporter.id for r in reporters):
                return JsonResponse(
                    {"error": "Reporter ID already exists"},
                    status=400
                )

            reporters.append(reporter.to_dict())
            write_data("reporters.json", reporters)

            return JsonResponse(
                reporter.to_dict(),
                status=201
            )

        except ValueError as error:
            return JsonResponse({"error": str(error)}, status=400)

        except (KeyError, json.JSONDecodeError):
            return JsonResponse(
                {"error": "Invalid or missing request data"},
                status=400
            )

    return JsonResponse(
        {"error": "Method not allowed"},
        status=405
    )

@csrf_exempt
def issues_api(request):

    if request.method == "POST":
        try:
            data = json.loads(request.body)

            priority = data["priority"]

            if priority == "critical":
                issue = CriticalIssue(
                    data["id"],
                    data["title"],
                    data["description"],
                    data["status"],
                    priority,
                    data["reporter_id"]
                )

            elif priority == "low":
                issue = LowPriorityIssue(
                    data["id"],
                    data["title"],
                    data["description"],
                    data["status"],
                    priority,
                    data["reporter_id"]
                )

            else:
                issue = Issue(
                    data["id"],
                    data["title"],
                    data["description"],
                    data["status"],
                    priority,
                    data["reporter_id"]
                )

            issue.validate()

            reporters = read_data("reporters.json")

            if not any(r["id"] == issue.reporter_id for r in reporters):
                return JsonResponse(
                    {"error": "Reporter not found"},
                    status=400
                )

            issues = read_data("issues.json")

            if any(i["id"] == issue.id for i in issues):
                return JsonResponse(
                    {"error": "Issue ID already exists"},
                    status=400
                )

            issue_data = issue.to_dict()
            issue_data["message"] = issue.describe()

            issues.append(issue_data)
            write_data("issues.json", issues)

            return JsonResponse(issue_data, status=201)

        except ValueError as error:
            return JsonResponse({"error": str(error)}, status=400)

        except (KeyError, json.JSONDecodeError):
            return JsonResponse(
                {"error": "Invalid or missing request data"},
                status=400
            )

    if request.method == "GET":
        issues = read_data("issues.json")

        issue_id = request.GET.get("id")
        status = request.GET.get("status")

        if issue_id:
            try:
                issue_id = int(issue_id)
            except ValueError:
                return JsonResponse(
                    {"error": "Invalid issue ID"},
                    status=400
                )

            for issue in issues:
                if issue["id"] == issue_id:
                    return JsonResponse(issue)

            return JsonResponse(
                {"error": "Issue not found"},
                status=404
            )

        if status:
            filtered_issues = [
                issue for issue in issues
                if issue["status"] == status
            ]

            return JsonResponse(filtered_issues, safe=False)

        return JsonResponse(issues, safe=False)

    return JsonResponse(
        {"error": "Method not allowed"},
        status=405
    )

