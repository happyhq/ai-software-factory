REQ ?= R-0002
TITLE ?= 用户登录支持手机号验证码
LEVEL ?= L2

init:
	python scripts/asfctl.py init

new:
	python scripts/asfctl.py new $(REQ) "$(TITLE)"

gate:
	python scripts/asfctl.py gate $(REQ) --level $(LEVEL)

status:
	python scripts/asfctl.py status $(REQ)

trace:
	python scripts/asfctl.py trace $(REQ)
