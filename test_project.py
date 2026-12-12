import pytest
import config
from main import 읽기, 정제

설정 = config.설정()
최댓값 = 설정["최댓값"]


def 행(분류, 값):
    return {
        설정["날짜열"]: "2026-03-01",
        설정["분류열"]: 분류,
        설정["수치열"]: 값
    }


def test_정상_행은_남는다():
    남김, 버림 = 정제([행("피자", "15000")], 설정)
    assert 남김 == [("2026-03-01", "피자", 15000)]


def test_빈_칸은_버린다():
    남김, 버림 = 정제([행("피자", "")], 설정)
    assert len(남김) == 0
    assert 버림["수치가 비어 있음"] == 1


def test_없는_파일은_오류를_낸다():
    with pytest.raises(FileNotFoundError):
        읽기("data/없는파일.csv")


@pytest.mark.parametrize("값, 남는가", [
    (최댓값 - 1, True),
    (최댓값, True),
    (최댓값 + 1, False),
])
def test_최댓값까지는_남는다(값, 남는가):
    남김, 버림 = 정제([행("피자", str(값))], 설정)
    assert (len(남김) == 1) == 남는가


def test_똑같은_행은_한_번만_센다():
    남김, 버림 = 정제([
        행("피자", "11304"),
        행("피자", "11304")
    ], 설정)
    assert len(남김) == 1