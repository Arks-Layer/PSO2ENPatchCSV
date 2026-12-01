<p align="center">
  <img src="http://i.imgur.com/OD8QlFQ.png" alt="PSO2 Logo"/>
</p>


# PSO2 한국어 패치 
PSO2 한국어 저장소에 오신 것을 환영합니다!

이 저장소는 PSO2 게임 텍스트를 일본어에서 한국어로 번역하기 위해 만들어졌습니다.

## 클래식 KO 로컬 CI

클래식 `KO` 워크트리에서 다음 명령을 실행하면 PR을 열기 전에 `.circleci/config.yml`의 빌드 단계를 Ubuntu에서 검사할 수 있습니다.

```powershell
wsl -d Ubuntu-24.04 -- python3 _tools/local_ci.py
```

Ubuntu 터미널에서는 `python3 _tools/local_ci.py`를 실행합니다. 처음 설정하는 Ubuntu에는 `git`, `python3-yaml`, `parallel`, `rsync`, `binutils`, `util-linux`가 필요합니다. 업스트림을 가져오려면 인터넷 연결이 필요합니다.

기본 검사는 현재 수정, 삭제 및 새 파일을 임시 Linux 체크아웃에 반영합니다. Git이 무시한 파일과 추적되지 않은 `_local_/` 작업 자료는 제외합니다. 커밋할 내용만 검사하려면 파일을 스테이징한 뒤 같은 명령 끝에 `--staged`를 붙이세요.

실패하면 첫 실패 단계와 로그 경로를 표시하고 오류 코드로 종료합니다. 단계별 로그와 생성된 PO, CSV, 커버리지 파일은 `_local/circleci/` 아래 실행별 폴더에 저장합니다.

## 도와주기
### 시작하기에 앞서/도와주는 방법

자세한 가이드는 이쪽에 있습니다. [가이드 라인 참조].
**현재 작업 중인 파일의 상황 공유는 꼭 해야하니**<br>
[PSO2 번역 작업 시트]에서 현재 작업중인 시트를 공유해주세요.

### 해야할 것
남은 인터페이스 번역<br>
스토리 번역<br>
가이드 라인 상세 작성


### 일본어를 모르는데 어떻게 도와주나요?
구글 번역기, 파파고 등을 통하여 번역한 후 원문과 함께 작성하여 검수요청을<br>
하시면 다른 편집자가 검수를 할 예정입니다.<br>
또한 오타나 문법 등의 검수작업을 도와주시는 것 역시 큰 도움이 됩니다!

### 공지사항

* 번역 한 파일은 반드시 files에서 꺼내야 합니다. 번역 작업 시작 시 files폴더 안에서 잘라내기를 이용하여 꺼내는걸 추천 하며, 한줄이라도 번역되지 않은 경우 다시 files로 넣어주세요.
* 번역에 관한 오타 제보 및 건의는 [여기서] 해주세요!

* csv 방식이기 때문에 따옴표 3개는 반드시 있어야 합니다.

* 특정 사이트의 비방 및 혐오표현은 절대 안됩니다.

[Files]: https://github.com/Arks-Layer/PSO2ENPatchCSV/tree/KR/Files
[여기서]: https://github.com/focuslite/PSO2ENPatchCSV/issues
[Wiki]: https://github.com/Arks-Layer/PSO2ENPatchCSV/wiki
[가이드 라인 참조]: https://1drv.ms/p/s!Aq5R5SRWzhIf6m-S98K2Aj6hrWZb?e=tcmQLZ
[PSO2 번역 작업 시트]: https://bit.ly/2EIsJaE
