from unittest import TestCase
from Flipside.Interfaces.metainterfaces.ManagedParameterClass import *
from Flipside.Region import Region
from Flipside.Node import *
from Flipside.test._fake_dataclasses import *
from Flipside.util.Instrumentation import flipside_instrument_function


class TestRegion(TestCase):

    def test_instrumentation(self):
        # global test function for all instrumentation functionality
        class test(ManagedParameterClass):
            def func(self, arg, kwarg=None):
                # Test local variable instrumentation
                d = {}
                a = 5
                d2 = d + 3 + a
                a = 7
                d["e"] = 1234
                self["this should not be modified"] = 4
                listcomp = [i for i in range(a) if i % 2]

                # Test if statement instrumentation
                if arg:
                    if arg == 5 or arg == 6:
                        if not arg:
                            if len(arg):
                                pass
                            elif arg:
                                pass
                            else:
                                pass
                        elif arg:
                            pass
                        pass
                    else:
                        pass

                # Test for and while loop instrumentation
                for i, j in range(self["asdf"]):
                    for i in arg:
                        while arg:
                            pass
                    else:
                        while arg == 3:
                            pass
                        else:
                            pass

        def compare_lines(l1, l2):

            # If they're both empty, return True
            if not len(l1) and not len(l2):
                return True

            # Since they are not both empty, if either of them is empty, return False, UNLESS the non-empty one
            # is only spaces
            if not len(l1) or not len(l2):
                if not l1.strip() and not l2.strip():
                    return True
                return False

            # Remove all non-indentation spaces from both l1 and l2
            def remove_non_indentation_spaces(s):
                ret = ""
                indentation_spaces = True
                for c in s:
                    if c == " ":
                        if indentation_spaces:
                            ret += c
                    else:
                        indentation_spaces = False
                        ret += c
                return ret
            l1 = remove_non_indentation_spaces(l1)
            l2 = remove_non_indentation_spaces(l2)

            # If both non-indentation-spaces-removed lines have no non-space content, then return True
            if not l1.strip() and not l2.strip():
                return True


            # If the provided lines are not equal with all non-indentation spaces removed, then return False. Otherwise,
            # return True.
            return l1 == l2

        instrumented_funcstr_should_be = 'def func(self,arg,kwarg=None):\n    self._statevardict["arg"] = arg\n    self._statevardict["kwarg"] = kwarg\n    # Test local variable instrumentation\n    self._statevardict["d"] = {}\n    self._statevardict["a"] = 5\n    self._statevardict["d2"] = self._statevardict["d"] + 3 + self._statevardict["a"]\n    self._statevardict["a"] = 7\n    self._statevardict["d"]["e"] = 1234\n    self["this should not be modified"] = 4\n    self._statevardict["listcomp"] = [self._statevardict["i"] for self._statevardict["i"] in range(self._statevardict["a"]) if self._statevardict["i"]%2]\n\n    # Test if statement instrumentation\n    if ConditionalOperation(self, self._statevardict["arg"], optype="if", continuation=None):\n        if ConditionalOperation(self, self._statevardict["arg"] == 5 or self._statevardict["arg"] == 6, optype="if", continuation="else"):\n            if ConditionalOperation(self, not self._statevardict["arg"], optype="if", continuation="elif"):\n                if ConditionalOperation(self, len(self._statevardict["arg"]), optype="if", continuation="elif"):\n                    pass\n                elif ConditionalOperation(self, self._statevardict["arg"], optype="elif", continuation="else"):\n                    pass\n                else:\n                    pass\n                ConditionalOperation(self, end=True)\n            elif ConditionalOperation(self, self._statevardict["arg"], optype="elif", continuation=None):\n                pass\n            ConditionalOperation(self, end=True)\n            pass\n        else:\n            pass\n        \n    # Test for and while loop instrumentation\n        ConditionalOperation(self, end=True)\n    ConditionalOperation(self, end=True)\n    for self._statevardict["i"],self._statevardict["j"] in ConditionalOperation(self, range(self["asdf"]), optype="for", continuation=None):\n        for self._statevardict["i"] in ConditionalOperation(self, self._statevardict["arg"], optype="for", continuation="else"):\n            if self._breakflag:\n                self._breakflag = False\n                break\n\n            while ConditionalOperation(self, self._statevardict["arg"], optype="while", continuation=None):\n                pass\n        else:\n            while ConditionalOperation(self, self._statevardict["arg"] == 3, optype="while", continuation="else"):\n                if self._breakflag:\n                    self._breakflag = False\n                    break\n\n                pass\n            else:\n                pass\n            ConditionalOperation(self, end=True)\n        ConditionalOperation(self, end=True)\n'
        instrumented_funcstr = flipside_instrument_function(test.func, return_new_function=False)
        print(instrumented_funcstr)

        correct_lines = instrumented_funcstr_should_be.splitlines()
        this_lines = instrumented_funcstr.splitlines()

        # strip all empty lines from both
        correct_lines = list(filter(lambda line: line.strip(), correct_lines))
        this_lines = list(filter(lambda line: line.strip(), this_lines))

        def diffstr():
            ret = ""
            for i in range(len(this_lines)):
                this_line = this_lines[i]
                correct_line = correct_lines[i]
                if compare_lines(this_line, correct_line):
                    ret += f"    {this_line}\n"
                else:
                    ret += f"--- {correct_line}\n"
                    ret += f"+++ {this_line}\n"
            return ret

        if len(correct_lines) != len(this_lines):
            self.fail(f"flipside_instrument_function returned an unexpected number of lines:\n{diffstr()}")

        all_lines_are_equal = all(compare_lines(correct_lines[i], this_lines[i]) for i in range(len(this_lines)))
        self.assertTrue(all_lines_are_equal, f"\n{diffstr()}")

    # def test_basic(self):
    #     class MySubRegion(Region):
    #         def flip(self):
    #             self["c"] = int_stlc(8, 30, 50)
    #     class MyRegion(Region):
    #         def flip(self):
    #             self["a"] = int_stlc(8, 50, 70)
    #             self["b"] = MySubRegion()
    #
    #     r = MyRegion()
    #
    #     rbytes = r.dataobj.tobytes()
    #
    #     self.assertTrue(rbytes[0]>=50 and rbytes[0]<= 70)
    #     self.assertTrue(rbytes[1]>=30 and rbytes[1]<= 50)



############################################################


    # def test_basic(self):
    #     class MyRegion(Region):
    #         def flip(self):
    #             self["a"] = UInt(8,5,5)
    #             self["b"] = String("hi world")
    #     reg = MyRegion()
    #     reg.generate()
    #     self.assertEqual(reg.dataobj.tobytes(),b'\x05hi world')
    #
    # def test_region_arithmetic(self):
    #     class MyRegion(Region):
    #         def flip(self):
    #             self["a"] = UInt(8, 0, 100)
    #             self["b"] = MySubRegion()
    #
    #     class MySubRegion(Region):
    #         def flip(self):
    #             self["a"] = (self["/a"] + 1) * 2
    #
    #     for i in range(1):
    #         reg = MyRegion()
    #         reg.generate()
    #         nums = [int(b) for b in reg.dataobj.tobytes()]
    #         self.assertEqual(nums[1],(nums[0]+1)*2)
    #
    # def test_bitwise_regions(self):
    #     class MyRegion(Region):
    #         def flip(self):
    #             self["byte:"] = UInt(3,MAXVAL)
    #             self["byte:"] = UInt(2,0)
    #             self["byte:"] = UInt(3,MAXVAL)
    #     reg = MyRegion()
    #     reg.generate()
    #     num = int(reg.dataobj.tobytes()[0])
    #     self.assertEqual(num, int("11100111",2))
    #
    # def test_immediate_conditionals(self):
    #     class MyRegion(Region):
    #         def flip(self):
    #             self["a"] = UInt(2)
    #             if self["a"]:
    #                 self["b"] = UInt(6,MAXVAL)
    #             else:
    #                 self["b"] = UInt(6,0)
    #     for i in range(20):
    #         reg = MyRegion()
    #         reg.generate()
    #         num = int(reg.dataobj.tobytes()[0])
    #         n1 = num >> 6
    #         n2 = num & 0x3f
    #         if n1:
    #             self.assertEqual(n2,0x3f)
    #         else:
    #             self.assertEqual(n2,0)
    #
    # def test_forward_references(self):
    #     class MyRegion(Region):
    #         def flip(self):
    #             self["a"] = self["b"] * 5
    #             self["b"] = UInt(8,0,50)
    #     for i in range(10):
    #         reg = MyRegion()
    #         reg.generate()
    #         nums = [int(b) for b in reg.dataobj.tobytes()]
    #         self.assertEqual(nums[0],nums[1]*5)
    #
    # def test_nested_references(self):
    #     class MyRegion(Region):
    #         def flip(self):
    #             self["a"] = UInt(8)
    #             self["b"] = UInt(8,0,self["a"])
    #             self["c"] = UInt(8,0,self["d"])
    #             self["d"] = UInt(8)
    #     for i in range(20):
    #         reg = MyRegion()
    #         reg.generate()
    #         nums = [int(b) for b in reg.dataobj.tobytes()]
    #         self.assertGreaterEqual(nums[0],nums[1])
    #         self.assertGreaterEqual(nums[3],nums[2])
    #
    # def test_subclass_arg_passing(self):
    #     class MyRegion(Region):
    #         def flip(self):
    #             self["hi"] = String("hello")
    #             for i in range(5):
    #                 self["a:"] = MySubRegion(i)
    #     class MySubRegion(Region):
    #         def flip(self,i):
    #             self["a"] = UInt(8,i)
    #     reg = MyRegion()
    #     reg.generate()
    #     self.assertEqual(reg.dataobj.tobytes(),b'hello\x00\x01\x02\x03\x04')
    #
    # def test_reassigning_values(self):
    #     class MyRegion(Region):
    #         def flip(self):
    #             self["a"] = UInt(8,5)
    #             self["b"] = self["a"] + 1
    #             self["a"] = UInt(8,7)
    #     reg = MyRegion()
    #     reg.generate()
    #     self.assertEqual(reg.dataobj.tobytes(),b'\x07\x08')
    #
    # def test_len(self):
    #     class MyRegion(Region):
    #         testing=True
    #         def flip(self):
    #             # we need to use the capitalized Len function, because by default, Python
    #             # takes the result of __len__ and feeds it into __index__ which requires
    #             # that the return value of __len__ is an integer, while we want it to
    #             # return a lazily-evaluated integer as a LazyClass instance.
    #             self["length"] = UInt(8,Len(self["data"]))
    #             self["data"] = String("")
    #             while randint(0,5):
    #                 self["data"] += b"e"
    #     reg = MyRegion()
    #     reg.generate()
    #
    #     b = reg.dataobj.tobytes()
    #     self.assertEqual(len(b),int(b[0]+1))
    #
    # def test_dataclass_region_mixing(self):
    #     class MyRegion(Region):
    #         def flip(self):
    #             self["a"] = UInt(8,self["b"]+1)
    #             self["b"] = UInt(8,5)
    #     reg = MyRegion()
    #     reg.generate()
    #     self.assertEqual(reg.dataobj.tobytes(),b'\x06\x05')
    #
    # def test_modify_after_solidify(self):
    #     class MyRegion(Region):
    #         def flip(self):
    #             self["a"] = MySubRegion()
    #             self["a"].solidify()
    #             self["a/b"] = UInt(8,5)
    #     class MySubRegion(Region):
    #         def flip(self):
    #             self["b"] = UInt(8,3)
    #     reg = MyRegion()
    #     reg.generate()
    #     self.assertEqual(reg.dataobj.tobytes(),b'\x05')
    #
    # def test_iops(self):
    #     class MyRegion(Region):
    #         def flip(self):
    #             self["a"] = UInt(8,5)
    #             self["a"] += 2
    #             self["a"] %= 5
    #     reg = MyRegion()
    #     reg.generate()
    #     self.assertEqual(reg.dataobj.tobytes(),b'\x02')
    #
    # def test_non_iop_self_modifications(self):
    #     class MyRegion(Region):
    #         def flip(self):
    #             self["a"] = UInt(8,5)
    #             self["a"] = self["a"] + UInt(8,7)
    #             self["a"] = self["a"]
    #     reg = MyRegion()
    #     reg.generate()
    #     self.assertEqual(reg.dataobj.tobytes(),b'\x0C')
    #
    # def test_empty_subregion(self):
    #     class MySubRegion(Region):
    #         def flip(self):
    #             pass
    #     class MyRegion(Region):
    #         def flip(self):
    #             self["a"] = MySubRegion()
    #     reg = MyRegion()
    #     reg.generate()
    #     self.assertEqual(reg.dataobj.tobytes(),b'')
    #
    # def test_node_expiry(self):
    #     class MyRegion(Region):
    #         def flip(self,expire_in_flipfunction=False):
    #             self["a"] = UInt(8,5)
    #             self["b"] = UInt(8,7)
    #             if expire_in_flipfunction:
    #                 self["a"].expire(self["b"])
    #
    #     reg = MyRegion(True)
    #     reg.generate()
    #     self.assertEqual(reg.dataobj.tobytes(),b"\x07\x07")
    #
    #     reg = MyRegion(False)
    #     reg.generate()
    #     reg["a"].expire(reg["b"])
    #     self.assertEqual(reg.dataobj.tobytes(),b"\x07\x07")
    #
    # def test_merge(self):
    #     class A(Region):
    #         def flip(self):
    #             self["a"] = UInt(8,5)
    #             self["b"] = ASubRegion()
    #     class ASubRegion(Region):
    #         def flip(self):
    #             self["placeholder:"] = UInt(8,0)
    #             self["c"] = UInt(8,7)
    #             self["placeholder:"] = UInt(8,0)
    #
    #     # We want to test the cases 1.1, 1.2, 2.2, and 2.3 from the merge() comments.
    #
    #     # Test 1.1
    #     class B(Region):
    #         def flip(self):
    #             self["/b/d"] = self["/a"]
    #     r = A()
    #     r.generate()
    #     r["b"].merge(B())
    #     self.assertEqual(r.dataobj.tobytes(),b"\x05\x00\x07\x00\x05")
    #
    #     # Test 1.2
    #     class B(Region):
    #         def flip(self):
    #             self["c"] = UInt(8,11)
    #     r = A()
    #     r.generate()
    #     r["b"].merge(B())
    #     self.assertEqual(r.dataobj.tobytes(),b"\x05\x00\x0b\x00")
    #
    #     # Test 2.3
    #     class B(Region):
    #         def flip(self):
    #             self["d"] = UInt(8, 11)
    #     r = A()
    #     r.generate()
    #     r["b"].merge(B())
    #     self.assertEqual(r.dataobj.tobytes(),b"\x05\x00\x07\x00\x0b")
    #
    # def test_node_removal(self):
    #     class MyRegion(Region):
    #         def flip(self):
    #             self["a"] = UInt(8,1)
    #             self["b"] = UInt(8,2)
    #     r = MyRegion()
    #     r.generate()
    #     r["b"].remove()
    #     self.assertEqual(r.dataobj.tobytes(),b"\x01")
    #
    # def test_conditional_generation_with_subregions(self):
    #
    #     class MyRegion(Region):
    #         def flip(self):
    #             self["a"] = UInt(8,0,3)
    #             self["b"] = ThenRegion() if self["a"]<2 else ElseRegion()
    #     class ThenRegion(Region):
    #         def flip(self):
    #             self["c"] = UInt(8,0xa) if self["/a"]==0 else UInt(8,0xb)
    #     class ElseRegion(Region):
    #         def flip(self):
    #             self["c"] = UInt(8,0xc)
    #
    #     # note: it may be necessary to handle Conditional objects differently
    #     # in the Region.__setitem__ logic.
    #
    #     r = MyRegion()
    #     r.generate()
    #
    #     print(r.tree.display())
    #     rbytes = r.dataobj.tobytes()
    #     print(r.tree.display())
    #     if int(rbytes[0]) == 0:
    #         self.assertEqual(int(rbytes[1]),0xa)
    #     elif int(rbytes[0]) == 1:
    #         self.assertEqual(int(rbytes[1]),0xb)
    #     else:
    #         self.assertEqual(int(rbytes[1]),0xc)
    #
    # def test_forward_reference_into_conditional_generation(self):
    #     class MyRegion(Region):
    #         def flip(self):
    #             self["sum"] = self["b/c"]+1
    #             self["a"] = UInt(8,0,3)
    #             self["b"] = ThenRegion() if self["a"]<2 else ElseRegion()
    #     class ThenRegion(Region):
    #         def flip(self):
    #             self["c"] = UInt(8,0xa) if self["/a"]==0 else UInt(8,0xb)
    #     class ElseRegion(Region):
    #         def flip(self):
    #             self["c"] = UInt(8,0xc)
    #
    #
    #     # The issue in this test case is that the /b node is marked phantom
    #     # (as it has children), so assigning a LazyClass to it has undefined behavior.
    #
    #
    #     r = MyRegion()
    #     r.generate()
    #     print(r.tree.display(show_phantom=True))
    #     rbytes = r.dataobj.tobytes()
    #     print(r.tree.display(show_phantom=True))
    #     print(rbytes)
    #     self.assertEqual(int(rbytes[0]),int(rbytes[2])+1)
    #
    # ##########################
    # # PARSING TESTS
    # #
    #
    # def test_generation_from_parsed_model(self):
    #     class MyRegion(Region):
    #         def flip(self):
    #             self["a"] = UInt(8,0,3)
    #             self["b"] = RandomAscii(self["a"])
    #
    #     r = MyRegion()
    #     r.generate()
    #     parseresult = r.parse(b"\x02AB")
    #     self.assertEqual(parseresult["a"].data,2)
    #     self.assertEqual(parseresult["b"].data,b"AB")
    #     self.assertEqual(r.dataobj.tobytes(),b"\x02AB")
    #
    # # This test just confirms that the matching functionality is able to identify
    # # matches for the simplest case, non-cross-referenced terminal nodes.
    # def test_match_terminal_non_xref(self):
    #     class MyRegion(Region):
    #         def flip(self):
    #             self["a"] = UInt(8,5)
    #             self["b"] = Bytes(b"\x07")
    #             self["c"] = RandomAscii(5)
    #
    #     r = MyRegion()
    #     r.generate()
    #     match = r.match(b"\x05\x07AAAAA\x69\x69")
    #     self.assertIsNotNone(match.length)
    #     match = r.match(b"\x03\x07AAAAA\x69\x69")
    #     print(match)
    #     self.assertIsNone(match.length)
    #     match = r.match(b"\x05\x09AAAAA\x69\x69")
    #     self.assertIsNone(match.length)
    #
    # # This test checks that, if one node is matched already, and another node
    # # as a backward-reference to the first node's value, then the node
    # # successfully ingests and validates the new node.
    # def test_match_terminal_backwards_xref(self):
    #     class MyRegion(Region):
    #         def flip(self):
    #             self["a"] = UInt(8,0,4)
    #             self["b"] = RandomAscii(self["a"])
    #
    #     r = MyRegion()
    #     r.generate()
    #     match = r.match(b"\x03ABCD")
    #     #print(match.length)
    #     self.assertEqual(match.matched_dataobj.tobytes(),b"\x03ABC")
    #
    # # This test addresses the edge case where a LazyClass is contained in a
    # # lazy parameter in a LazyClass object, but the LazyClass is not a reference
    # # to a different node, but rather just an independent object. That is,
    # # its the value of the lazy parameter will never be matched for, because
    # # it was only instantiated to provide a value to the containing LazyClass.
    # def test_match_terminal_nonintegrated_xref(self):
    #     class MyRegion(Region):
    #         def flip(self):
    #             self["a"] = UInt(8,UInt(8,0x69))
    #
    #     r = MyRegion()
    #     r.generate()
    #     parseresult = r.parse(b"\x69")
    #     self.assertEqual(parseresult["a"].data,0x69)
    #
    #
    # def test_match_terminal_forwards_length(self):
    #     class MyRegion(Region):
    #         def flip(self):
    #             self["a"] = UInt(8,Len(self["b"]))
    #             self["b"] = UInt(8)
    #
    #     r = MyRegion()
    #     r.generate()
    #     parseresult = r.parse(b"\x08\x69")
    #     self.assertEqual(parseresult["a"].data,8)
    #     self.assertEqual(parseresult["b"].data,0x69)
    #
    # # For this test case:
    # #   - Terminal and nonterminal DataClass objects will need to be distinguished
    # #       from one another
    # #   - Matching will need to be split into two parts for terminal data regions:
    # #       the consuming of the data, and the validation of the consumed data
    # #   - Somehow, consuming the data in the "b" node will need to trigger the
    # #       validation callback of the "a" node
    # def test_match_terminal_forwards_xref(self):
    #     class MyRegion(Region):
    #         def flip(self):
    #             self["a"] = UInt(8,self["b"])
    #             self["b"] = UInt(8,0,4)
    #
    #     r = MyRegion()
    #     r.generate()
    #     match = r.match(b"\x03\x03")
    #     self.assertEqual(match.matched_dataobj.tobytes(),b"ABC\x03")
    #
    #     r = MyRegion()
    #     r.generate()
    #     match = r.match(b"\x03\x04")
    #     self.assertIsNone(match.length)
    #
    # def test_match_nonterminal_forwards_xref(self):
    #     class MyRegion(Region):
    #         def flip(self):
    #             self["a"] = RandomAscii(self["b"])
    #             self["b"] = UInt(8,0,4)
    #
    #     r = MyRegion()
    #     r.generate()
    #     match = r.match(b"ABC\x03")
    #     self.assertEqual(match.matched_dataobj.tobytes(),b"ABC\x03")
    #
    #     r = MyRegion()
    #     r.generate()
    #     match = r.match(b"AB\x03")
    #     self.assertIsNone(match.length)
    #
    # # This test confirms the following properties of the non-terminal matching
    # # functionality:
    # #    - Matches arbitrary-length content greedily
    # #    - Backtracks successfully to satisfy remaining subexpressions
    # def test_match_non_terminal_non_xref(self):
    #     class MyRegion(Region):
    #         def flip(self):
    #             self["a"] = RandomAscii(STAR)
    #
    #     r = MyRegion()
    #     r.generate()
    #     match = r.match(b"ABCD")
    #     self.assertEqual(match["a"],b"ABCD")
    #
    #     class MyRegion(Region):
    #         def flip(self):
    #             self["a"] = RandomAscii(STAR)
    #             self["b"] = String("AA")
    #
    #     r = MyRegion()
    #     r.generate()
    #     match = r.match(b"ABCDAA")
    #     self.assertEqual(match["a"],b"ABCD")
    #     self.assertEqual(match["b"],b"AA")
    #
    # # The two test cases below, if you can get them working with a generic and
    # # elegantly coded solution, you are a genius. I have thought about this for
    # # a long while, and every approach to supporting forward references in
    # # matching groups requires a complicated recursive resolution that requires
    # # mixed knowledge of the lengths, acceptable values, and already-decided
    # # values of various nodes of either forward-referenced or backward-referenced
    # # variety. Combining this into a concise interface was too difficult a task
    # # for the amount of time I was willing to spend on it, but it would be supremely
    # # cool to see a working solution.
    # # ---------------------------------------
    # # # Tests the case where the region consists only of terminal symbols, but
    # # # the length of the symbols are dependent on forward references.
    # # def test_match_terminal_xref(self):
    # #     class MyRegion(Region):
    # #         def flip(self):
    # #             self["a"] = RandomAscii(self["b"])
    # #             self["b"] = UInt(8,4)
    # #
    # #     r = MyRegion()
    # #     r.generate()
    # #     match = r.match(b"asd\x03")
    # #     self.assertIsNotNone(match)
    # #
    # # # Tests the case where the region consists of a mix of terminal and
    # # # non-terminal symbols, with forward references. This is intended to be
    # # # the most comprehensive test case I can manage.
    # # def test_match_non_terminal_xref(self):
    # #     class MyRegion(Region):
    # #         def flip(self):
    # #             self["a"] = self["c"]*self["e"]
    # #             self["b"] = RandomAscii(self["e"])
    # #             self["c"] = RandomAscii(self["d"])
    # #             self["d"] = UInt(8,0,4)
    # #             self["e"] = UInt(8,0,4)
    # #
    # #     r = MyRegion()
    # #     r.generate()
    # #     match = r.match(b"AAAABCA\x01\x03")
    # #     self.assertEqual(match["a"],b"AAA")
    # #     self.assertEqual(match["b"],b"ABC")
    # #     self.assertEqual(match["c"],b"A")
    # #     self.assertEqual(match["d"],b"\x01")
    # #     self.assertEqual(match["e"],b"\x03")
    #
    #
    # def test_match_conditional(self):
    #     class MyRegion(Region):
    #         def flip(self):
    #             self["a"] = UInt(8,0,3)
    #             self["b"] = ThenRegion() if self["a"]<2 else ElseRegion()
    #     class ThenRegion(Region):
    #         def flip(self):
    #             self["c"] = UInt(8,0xa) if self["/a"]==0 else UInt(8,0xb)
    #     class ElseRegion(Region):
    #         def flip(self):
    #             self["c"] = UInt(8,0xc)
    #
    #     r = MyRegion()
    #     r.generate()
    #     parseresult = r.parse(b"\x00\x0a")
    #     self.assertEqual(parseresult["b/c"].data,0xa)
    #
    # def test_generate_from_nonterminal_syntax_elements(self):
    #     class MySubRegion(Region):
    #         def flip(self):
    #             self["title"] = RandomAscii(5)
    #             self["blah"] = UInt(8)
    #     class MyRegion(Region):
    #         def flip(self):
    #             # todo: implement Count function
    #             self["count"] = UInt(8,Count(self["subregion"]))
    #             for i in self.STAR(5):  # any number when parsing, about 5 when generating
    #                self["subregion:"] = MySubRegion()
    #
    #     # todo: finish this test case
    #     # todo: get the syntax elements implemented in Region and Node, and have the Region attributes point to the Node attributes
























