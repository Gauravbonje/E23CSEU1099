import heapq
from datetime import datetime


class Notification:

    def __init__(
        self,
        notification_id,
        notification_type,
        message,
        created_at
    ):

        self.notification_id = notification_id

        self.notification_type = notification_type

        self.message = message

        self.created_at = created_at

        self.priority_score = self.calculate_priority()

    def calculate_priority(self):

        type_weights = {
            "placement": 5,
            "exam": 4,
            "result": 3,
            "event": 2,
            "general": 1
        }

        base_score = type_weights.get(
            self.notification_type,
            1
        )

        current_time = datetime.now()

        age_minutes = (
            current_time - self.created_at
        ).total_seconds() / 60

        recency_bonus = max(
            0,
            1000 - age_minutes
        )

        return base_score * 1000 + recency_bonus

    def __lt__(self, other):

        return self.priority_score < other.priority_score


def get_top_notifications(
    notifications,
    k=10
):

    min_heap = []

    for notification in notifications:

        if len(min_heap) < k:

            heapq.heappush(
                min_heap,
                notification
            )

        else:

            if (
                notification.priority_score >
                min_heap[0].priority_score
            ):

                heapq.heappop(min_heap)

                heapq.heappush(
                    min_heap,
                    notification
                )

    return sorted(
        min_heap,
        key=lambda x: x.priority_score,
        reverse=True
    )


if __name__ == "__main__":

    sample_notifications = [

        Notification(
            1,
            "placement",
            "Google interview shortlist announced",
            datetime.now()
        ),

        Notification(
            2,
            "event",
            "Coding contest starts tonight",
            datetime.now()
        ),

        Notification(
            3,
            "result",
            "Semester results published",
            datetime.now()
        ),

        Notification(
            4,
            "general",
            "Library timing updated",
            datetime.now()
        )
    ]

    top_notifications = get_top_notifications(
        sample_notifications,
        k=3
    )

    print("\nTop Priority Notifications:\n")

    for notification in top_notifications:

        print({
            "id": notification.notification_id,
            "type": notification.notification_type,
            "message": notification.message,
            "priority": notification.priority_score
        })