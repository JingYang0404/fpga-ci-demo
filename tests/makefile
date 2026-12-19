SIM ?= icarus
TOPLEVEL_LANG ?= verilog

VERILOG_SOURCES += $(CURDIR)/../rtl/and_or.v

COCOTB_TOPLEVEL = and_or
COCOTB_TEST_MODULES = test_and_or

include $(shell cocotb-config --makefiles)/Makefile.sim
