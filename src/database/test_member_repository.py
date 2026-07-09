from src.database.member_repository import MemberRepository


def main():
    repository = MemberRepository()

    members = repository.get_members()

    print(members.head())
    print(f"\nTotal Members: {len(members)}")


if __name__ == "__main__":
    main()