
from unittest import TestCase
import Typestrict
import typing
import types
from collections.abc import Callable
class TestTypestrict(TestCase):
    
    
    ### _check_matching tests 
    def test_check_matching_literal_fail(self):
        """
        #### Function:
            - Typestrict._check_matching
        #### Inputs:
            -@funcname: 'testfunc'
            -@key: 'testkey'
            -@value: 'picklistval1'
            -@typehint: Literal with 'picklistval1' NOT in it 
        #### Expected Behaviour:
            - This tests case 3
            - the get_origin returns Non-none, so enters the first condition
            - the origin is typing.Literal, so the expected values are compared agains the incoming one
            - the incoming value isn't in the expected values, so return False and an error message
        #### Assertions:
            - The returned ComparisonResult has False and an expected error message
        """
        resp = Typestrict._check_matching(funcname='testfunc', key='testkey', value='picklistval1', typehint=typing.Literal['something1', 'something2'])
        expected_error_message = f'Argument "testkey" in function "testfunc" expected value in "(\'something1\', \'something2\')", got "picklistval1"'
        assert(resp.error_message == expected_error_message)
        assert(resp.passes == False)
        
    def test_check_matching_literal_pass(self):
        """
        #### Function:
            - Typestrict._check_matching
        #### Inputs:
            -@funcname: 'testfunc'
            -@key: 'testkey'
            -@value: 'picklistval1'
            -@typehint: Literal, with 'picklistval1' in it
        #### Expected Behaviour:
            - This tests case 4, The get_origin returns non-None, so enter the first condition
            - the origin is a Literal, so the expected values are compared agains the incoming value
            - the incoming value is in the expected value list, so return True 
        #### Assertions:
            - the returned ComparisonResult has (True, '')
        """
        resp = Typestrict._check_matching(funcname='testfunc', key='testkey', value='picklistval1', typehint=typing.Literal['Something', 'picklistval1'])
        assert(resp.error_message == '')
        assert(resp.passes == True)
        
    def test_check_matching_origin_list_fail(self):
        """
        #### Function:
            - Typestrict._check_matching
        #### Inputs:
            -@funcname: 'testfunc'
            -@key: 'testkey'
            -@value: a dict (i.e, not a list)
            -@typehint: types.GenericAlias, with origin List, args = str
        #### Expected Behaviour:
            - This tests case 5, the get_origin returns non-none so enter the if
            - the origin isn't Literal, so enter the else, within this the origin doesn't match the type of the incoming
                value so return fail
        #### Assertions:
            - the returned ComparisonResult has passes == False, and the expected error message
        """
        input_hint = types.GenericAlias(list, str)
        resp = Typestrict._check_matching(funcname='testfunc', key='testkey', value={'test': 'val'}, typehint=input_hint)
        assert(resp.error_message == f'Argument "testkey" in function "testfunc" expected value of type "<class \'list\'>", got "<class \'dict\'>"')
        assert(resp.passes == False)
        
    def test_check_matching_origin_list_pass(self):
        """
        #### Function:
            - Typestrict._check_matching
        #### Inputs:
            -@funcname: 'testfunc'
            -@key: 'testkey'
            -@value: a list, of strings
            -@typehint: types.GenericAlis, with origin List, args = str 
        #### Expected Behaviour:
            - This tests case 6,
            - get_origin returns a value, so the if is entered
            - the origin isn't literal, and the type does match, so return passes
        #### Assertions:
            - the returned ComparisonResult passes, and has no error message
        """
        input_hint = types.GenericAlias(list, str)
        resp = Typestrict._check_matching(funcname='testfunc', key='testkey', value=['test'], typehint=input_hint)
        assert(resp.error_message == '')
        assert(resp.passes == True)
        
    def test_check_matching_subclass_pass(self):
        """
        #### Function:
            - Typestrict._check_matching
        #### Inputs:
            -@funcname: 'testfunc'
            -@key: 'testkey'
            -@value: instance of SubExample class, which is a subclass of SuperExample
            -@typehint: SuperExample 
        #### Expected Behaviour:
            - This tests case 7, 
            - the get_origin returns None so the else is returned 
            - Subclass is found as a subclass of Superclass, so the returned statement passes 
        #### Assertions:
            - the returned ComparisonResult passes, and has no error message
        """
        class Superclass:
            arg1: str
            def __init__(self, arg1):
                self.arg1 = arg1
        
        class Subclass(Superclass):
            arg2: str
            def __init__(self, arg1, arg2):
                super().__init__(arg1)
                self.arg2 = arg2
        
        inp = Subclass(arg1='1', arg2='2')
        resp = Typestrict._check_matching(funcname='testfunc', key='testkey', value=inp, typehint=Superclass)
        assert(resp.error_message == '')
        assert(resp.passes == True)
        
    def test_check_matching_class_input_fail(self):
        """
        #### Function:
            - Typestrict._check_matching
        #### Inputs:
            -@funcname: 'testfunc'
            -@key: 'testkey'
            -@value: a class, but NOT the typehint class 
            -@typehint: a class 
        #### Expected Behaviour:
            - This tests case 8
            - The get_origin returns none, the incoming value isn't a subclass of the 
                the typehint
            - the incoming value doesn't match the typehint, so an error is returned
        #### Assertions:
            - The returned ComparisonResult has passes = False, and an error message
        """
        class HintClass:
            arg1: str
            
        class InputClass:
            val: str
            def __init__(self, val):
                self.val = val
        inp = InputClass('1')
        resp = Typestrict._check_matching(funcname='testfunc', key='testkey', value=inp, typehint=HintClass)
        assert(resp.error_message == f'Argument "testkey" in function "testfunc" expected value of type "{HintClass}", got "{type(inp)}"')
        assert(resp.passes == False)
        
    def test_check_matching_primitive_input_fail(self):
        """
        #### Function:
            - Typestrict._check_matching
        #### Inputs:
            -@funcname: 'testfunc'
            -@key: 'testkey'
            -@value: a list
            -@typehint: str
        #### Expected Behaviour:
            - thie tests case 8 
            - the get_origin returns None, the incoming value isn't a subclass either
            - the incoming value doesn't match the type of the typehint, return not passing
        #### Assertions:
            - the returned ComparisonResult has Passes=False, and an error message
        """        
        resp = Typestrict._check_matching(funcname='testfunc', key='testkey', value=[1], typehint=str)
        assert(resp.error_message == f'Argument "testkey" in function "testfunc" expected value of type "<class \'str\'>", got "<class \'list\'>"')
        assert(resp.passes == False)
        
    def test_check_matching_class_input_pass(self):
        """
        #### Function:
            - Typestrict._check_matching
        #### Inputs:
            -@funcname: 'testfunc'
            -@key: 'testkey'
            -@value: a class, same as the typehint class
            -@typehint: a class 
        #### Expected Behaviour:
            - This tests case 9
            - The get_origin returns none, the incoming value isn't a subclass of the 
                the typehint
            - the incoming value DOES match the typehint, so returns passing
        #### Assertions:
            - The returned ComparisonResult has passes = True, and no error message
        """
        class HintClass:
            arg1: str
            def __init__(self, arg1: str):
                self.arg1 = arg1
                
        inp = HintClass('test')
        resp = Typestrict._check_matching(funcname='testfunc', key='testkey', value=inp, typehint=HintClass)
        assert(resp.error_message == '')
        assert(resp.passes == True)
        
    def test_check_matching_primitive_input_pass(self):
        """
        #### Function:
            - Typestrict._check_matching
        #### Inputs:
            -@funcname: 'testfunc'
            -@key: 'testkey'
            -@value: a list
            -@typehint: list
        #### Expected Behaviour:
            - this tests case 9
            - the get_origin returns None, the incoming value isn't a subclass either
            - the incoming value DOES match the type of the typehint, return passing
            - this differs from tesst 'test_check_matching_origin_list_pass' because the [str] typehint makes
                the get_origin return non-null
        #### Assertions:
            - the returned ComparisonResult has Passes=True, and no error message
        """        
        resp = Typestrict._check_matching(funcname='testfunc', key='testkey', value=[1], typehint=list)
        assert(resp.error_message == '')
        assert(resp.passes == True)
        
    def test_check_matching_callable_pass(self):
        """
        #### Function:
            - Typstrict._check_matching
        #### Inputs:
            -@funcname: 'testfunc'
            -@key: 'testkey'
            -@value: a function
            -@typehint: Callable
        #### Expected Behaviour:
            - This tests case 9
            - The get_origin returns None, the incoming value isn't a subclass either 
            - the incoming value DOES match the type of the typehint, return passing
        #### Assertions:
            - the returned ComparisonResult has passes=True, and no error message
        """
        def examplefunc():
            print('here')
        resp = Typestrict._check_matching(funcname='testfunc', key='testkey', value=examplefunc, typehint=Callable)
        assert(resp.error_message == '')
        assert(resp.passes == True)
        
    def test_check_matching_callable_fail(self):
        """
        #### Function:
            - Typestrict._check_matching
        #### Inputs:
            -@funcname: 'testfunc'
            -@key: 'testkey'
            -@value: a string
            -@typehint: Callable
        #### Expected Behaviour:
            - This tests case 8 
            - the get_origin returns None, the incoming value isn't a subclass either 
            - the incoming value DOES NOT match the type of the typehint, return error 
        #### Assertions:
            - the returned ComparisonResult has passes=False, and an error message
        """
        resp = Typestrict._check_matching(funcname='testfunc', key='testkey', value='test', typehint=Callable)
        assert(resp.error_message == 'Argument "testkey" in function "testfunc" expected value of type "<class \'collections.abc.Callable\'>", got "<class \'str\'>"')
        assert(resp.passes == False)
        
    def test_check_matching_union_primitive_pass(self):
        """
        #### Function:
            - Typestrict._check_matching
        #### Inputs:
            -@funcname: 'testfunc'
            -@key: 'testkey'
            -@value: a string 
            -@typehint: Union, str or int
        #### Expected Behaviour:
            - This tests case 1
            - The get_origin returns non-None, and is a UnionType, so the values in the 
                args are each checked, the second one returns True, so a ComparisonResult is returned passing
        #### Assertions:
            - The returned ComparisonResult has passes== True and no error message
        """
        resp = Typestrict._check_matching(funcname='testfunc', key='testkey', value='test', typehint=(str | int))
        assert(resp.error_message == '')
        assert(resp.passes == True)
        
    def test_check_matching_union_primitive_fail(self):
        """
        #### Function;
            - Typestrict._check_matching
        #### Inputs:
            -@funcname: 'testfunc' 
            -@key: 'testkey'
            -@value: a string
            -@typehint: Union, int or float
        #### Expected Behaviour:
            - This tests case 2
            - The get_origin returns non-None, and is a Uniontype, so tha values in the args are checked 
            - None of the args match the incoming type, so a ComparisonResult returns failing 
        #### Assertions:
            - the returned ComparisonResult has passes == False, and an error message
        """
        resp = Typestrict._check_matching(funcname='testfunc', key='testkey', value='test', typehint=(int | float))
        assert(resp.error_message == 'Argument "testkey" in function "testfunc" expected value in (<class \'int\'>, <class \'float\'>), got "<class \'str\'>" of value "test"')
        assert(resp.passes == False)
    
    def test_check_matching_union_literal_pass(self):
        """
        #### Function:
            - Typestrict._check_matching
        #### Inputs:
            -@funcname: 'testfunc'
            -@key: 'testkey'
            -@value: a string (found within the Literal)
            -@typehint: Union, literal or float
        #### Expected Behaviour:
            - This tests case 1
            - the get_origin returns non-None, and is a unionType, so the values in the args are checked
            - One of these args itself has get_origin returns non-none, it's a literal, one of these values in here
                does match the incoming string, so it returns a passing ComparisonResult
            - this meets case 1 and returns a comparisonResult itself again 
        #### Assertions:
            - The returned comparisonResult has passes == True, and no error message
        """
        resp = Typestrict._check_matching(funcname='testfunc', key='testkey', value='test', typehint = (typing.Literal['test', 'example'] | int))
        assert(resp.error_message == '')
        assert(resp.passes == True)

    def test_check_matching_union_literal_fail(self):
        """
        #### Function:
            - Typestrict._check_matching
        #### Inputs:
            -@funcname: 'testfunc'
            -@key: 'testkey'
            -@value: a string (not found wtihin the literal)
            -@typehint: Union, literal or float
        #### Expected Behaviour:
            - This tests case 2
            - the get_origin returns non-None, and is a unionType, so the values in the args are checked
            - one of these args itself has a get_origin return non-none, as it's a literal
            - none of the values in the Literal match the incoming string, so it returns a passing ComparisonResult
            - this comparisonResult is passed up to the previous call, which returns it 
        #### Assertions:
            - the returned ComparisonResult has passes = False, and no error message
        """
        resp = Typestrict._check_matching(funcname='testfunc', key='testkey', value='test', typehint=(typing.Literal['val1', 'val2'] | float))
        assert(resp.error_message == 'Argument "testkey" in function "testfunc" expected value in (typing.Literal[\'val1\', \'val2\'], <class \'float\'>), got "<class \'str\'>" of value "test"')    
        assert(resp.passes == False)
                
    def test_check_matching_union_class_pass(self):
        """
        #### Function:
            - Typestrict._check_matching
        #### Inputs:
            -@funcname: 'testfunc'
            -@key: 'testkey'
            -@value: a class (found in union)
            -@typehint: union, 2 classes
        #### Expected Behaviour:
            - This tests case 1
            - the get_origin returs non-None, and is a unionType, so the values in the args are checked 
            - one of the classes matches the incoming value, so it returns a passing ComparisonResult
        #### Assertions:
            - The returned ComparisonResult has passes == True and no error message
        """
        class ExampleClass1:
            pass
        
        class ExampleOther:
            pass
        
        instance = ExampleClass1()
        resp = Typestrict._check_matching(funcname='testfunc', key='testkey', value = instance, typehint=(ExampleClass1 | ExampleOther))
        assert(resp.error_message == '')
        assert(resp.passes == True)
    
    def test_check_matching_union_class_fail(self):
        """
        #### Function:
            - Typestrict._check_matching
        #### Inputs:
            -@funcname: 'testfunc'
            -@key: 'testkey'
            -@value: a class (not found in union)
            -@typehint: union, 2 classes
        #### Expected Behaviour:
            - this tests case 2 
            - the get_origin returs non-none, and is a unionType, so the values in the union are checked
            - neither of them match the incoming value, so it returns a failing ComparisonResult
        #### Assertions:
            - The returned ComparisonResult has passes == False, and an error message
        """
        class ExampleClass1:
            pass
        
        class ExampleOther:
            pass
        
        class RealClass:
            pass
        
        instance = ExampleOther()
        thint = (ExampleClass1 | RealClass)
        resp = Typestrict._check_matching(funcname='testfunc', key='testkey', value = instance, typehint=thint)
        assert(resp.error_message == f'Argument "testkey" in function "testfunc" expected value in {typing.get_args(thint)}, got "{type(instance)}" of value "{instance}"')
        
        
    ### ---- _check_kwargs tests ----
    
    def test_check_kwargs_all_passing(self):
        """
        #### Function: 
            - Typestrict._check_kwargs
        #### Inputs:
            -@funcname: 'testfunc'
            -@kwargs_dict: dict 
            -@typehint_dict: dict 
        #### Expected Behaviour:
            - each item in the dict is looped through, their keys are all in the typehint 
                dict so it's checked and _check_matching passes for each of them
            - a passing ComparisonResult is returned after the loop completes
        #### Assertions:
            - the returned ComparisonResult passes and has no error message
        """
        typehint_dict = {
            'key1': str,
            'key2': int
        }
        input_dict = {'key': 'test', 'key2': 1}
        resp = Typestrict._check_kwargs('testfunc', input_dict, typehint_dict)
        assert(resp.error_message == '')
        assert(resp.passes == True)
        
    def test_check_kwargs_empty_typehint_dict(self):
        """
        #### Function:
            - Typestrict._check_kwargs
        #### Inputs:
            -@funcname: 'testfunc'
            -@kwargs_dict: dict
            -@typehint_dict: empty dict
        #### Expected Behaviour:
            - The items in the kwarg_dict are looped through
                and because they're not in the typehint_dict the loop skips
            - _check_matching is not called on any of them, return passing
        #### Assertions:
            - The returend ComparisonResult has passes=True and no error message 
        """
        input_dict = {'key': 'test', 'key2': 1}
        resp = Typestrict._check_kwargs('testfunc', input_dict, {})
        assert(resp.error_message == '')
        assert(resp.passes == True)

    def test_check_kwargs_empty_kwargs(self):
        """
        #### Function:
            - Typestrict._check_kwargs
        #### Inputs:
            -@funcname: 'testfunc'
            -@kwargs_dict: empty dict
            -@typehint_dict: dict
        #### Expected Behaviour:
            - Because there are no items to loop over it returns a pass
        #### Assertions:
            - The returned ComparisonResult has passes=True and no error message
        """
        resp = Typestrict._check_kwargs('testfunc', {}, {'type1': int})
        assert(resp.error_message == '')
        assert(resp.passes == True)
    
    
    def test_check_kwargs_fail(self):
        """
        #### Function:
            - Typestrict._check_kwargs
        #### Inputs:
            -@funcname: 'testfunc'
            -@kwargs_dict: a dict, one value doesn't match the typehint
            -@typehint_dict: a dict
        #### Expected Behaviour:
            - the kwargs_dict items are looped over and _check_matching is called on them
            - on the loop for 'mismatch' key the _check_matching returns .passes = False,
                so this comparisonResult is returned
        #### Assertions:
            - The returned ComparisonResult has passes=False and the expected error message
        """
        k_dict = {'key1':'string', 'key2': 1, 'key3': ['test'], 'key4': {'nested': 'nested'} }
        hint_dict = {'key1': str, 'key2': int, 'key3': dict, 'key4': dict}
        resp = Typestrict._check_kwargs('testfunc', k_dict, hint_dict)
        assert(resp.error_message == 'Argument "key3" in function "testfunc" expected value of type "<class \'dict\'>", got "<class \'list\'>"')
        assert(resp.passes == False)
        
    
    ### --- _construct_kwargs tests --- 
    
    def test_construct_kwargs_all_args(self):
        """
        #### Function:
            - Typestrict._construct_kwargs
        #### Inputs:
            -@args_list: list of values
            -@skwargs_dict: empty dict
            -@hint_dict: dict of same length as the args_list
        #### Expected Behaviour:
            - The args_list is looped through with the typehint list 
                and the arguments are added to the returned list under their corresponding
                hint keys
            - there are no kwargs so nothing else is added to the dict
        #### Assertions:
            - the returned dict has the expected values in it 
        """
        input_args = ['string1', 1, (1, 2)]
        hint_dict = {'arg1': str, 'arg2': int, 'arg3': tuple}
        resp_dict = Typestrict._construct_kwargs(input_args, {}, hint_dict)
        expected_dict = {'arg1' : 'string1', 'arg2': 1, 'arg3': (1,2)}
        assert(resp_dict == expected_dict)
        
    def test_construct_kwargs_all_kwargs(self):
        """
        #### Function:
            - Typestrict._construct_kwargs
        #### Inputs:
            -@args_list: empty list
            -@kwargs_dict: dict
            -@typehint_dict: non-empty dict
        #### Expected Behaviour:
            - There are no args in the arg_list, so the zip iteration doesn't progress
                due to the empty list
            - all the kwargs are added to the returned list
        #### Assertions:
            - The returned list matches expectations
        """   
        input_kwargs = {'arg1' : 'string1', 'arg2': 1, 'arg3': (1,2)}
        hint_dict = {'arg1': str, 'arg2': int, 'arg3': tuple}
        resp_dict = Typestrict._construct_kwargs({}, input_kwargs, hint_dict)
        assert(resp_dict == input_kwargs)
        
    def test_construct_kwargs_mixed(self):
        """
        #### Function:
            - Typestrict._construct_kwargs
        #### Inputs:
            -@args_list: list of 2 values
            -@kwargs_dict: dict of 2 values
            -@typehint_dict: dict of 4 values
        #### Expected Behaviour:
            - The zip loop goes through the args_list and the first 2 elements in the hint_dict 
                simultaneously, adding the args to the return_dict against the hint keys 
            - the kwargs are also added to the returned dict
        #### Assertions:
            - The returned dict has both the args (stored against their hint names), and the kwargs in it 
        """
        input_args = ['string1', 1]
        input_kwargs = {'key3': 'secondstring', 'key4': (1,2)}
        hint_dict = {'key1': str, 'key2': int, 'key3': str, 'key4': tuple}
        resp_dict = Typestrict._construct_kwargs(input_args, input_kwargs, hint_dict)
        expected_dict = {'key1': 'string1', 'key2': 1, 'key3': 'secondstring', 'key4': (1,2)}
        assert(resp_dict == expected_dict)
        
    
    ### --- typestrict/analyse_arguments tests ---
    
    def test_typestrict_no_args_no_kwargs_pass(self):
        """
        #### Function:
            - Typestrict.typestrict
        #### Inputs:
            -@func: function called using no args or kwargs
        #### Expected Behaviour:
            - analyse_arguments is called
            - The function has no arguments in the definition, so the first condition isn't met
            - the length of args + kwargs is 0, so just return function result 
        #### Assertions:
            - The value from the func passed in is returned (implicitly asserts is passes)
        """
        @Typestrict.typestrict
        def example_func():
            return('expected value')
        
        resp = example_func()
        assert(resp == 'expected value')
    
    def test_typestrict_no_args_no_kwargs_fail(self):
        """
        #### Function:
            - Typestrict.typestrict
        #### Inputs:
            -@func: function called using no args and no kargs (but has an argument in the definition)
        #### Expected Behaviour:
            - analyse_arguments is called
            - no arguments or kwargs were passed in so neither condition is entered, 
                the function is called, and is missing an argument so throws an exception 
        #### Assertions:
            - The expected exception is thrown 
        """
        @Typestrict.typestrict
        def example_func(arg1: str):
            return(f'expected_{arg1}')

        with self.assertRaises(Exception) as context:        
            resp = example_func()
        assert('missing 1 required positional argument' in str(context.exception))

    def test_typestrict_self_only_arg(self):
        """
        #### Function:
            - Typestrict.typestrict
        #### Inputs:
            -@func: function called using only one arg, Self 
        #### Expected Behaviour:
            - analyse_arguments is called 
            - The argspec is > 0, and the first argument is Self
                so the arg that is passed in is popped off the list
            - the remaining args_used list is empty, so the function is called 
            (same call twice, there are 2 syntaxes for the same behaviour)
        #### Assertions:
            - the value from the func passed in is returned (implicitly asserts it passes)
        """
        class ExampleClass:
            def __init__(self):
                pass
            
            @Typestrict.typestrict
            def examplefunc(self):
                return('example value')
        
        instance = ExampleClass()
        resp = instance.examplefunc()
        assert(resp == 'example value')
        resp = ExampleClass.examplefunc(instance)
        assert(resp == 'example value')
        
    def test_typestrict_self_only_kwargs(self):
        """
        #### Function:
            - Typestrict.typestrict
        #### Inputs:
            -@func: function called using only one kwarg, self
        #### Expected Behaviour:
            - analyse_arguents is called 
            - The argspec is > 0, and the first keyword argument is Self,
                so it's deleted from the Keyword dict 
            - There are no remaning kwargs, so the function is called 
        #### Assertions: 
            - the value from the func passed in is returned (implicitly asserts it passes)
        """
        class ExampleClass:
            def __init__(self):
                pass
            
            @Typestrict.typestrict
            def examplefunc(self):
                return('example value')
            
        instance = ExampleClass()
        resp = ExampleClass.examplefunc(self=instance)
        assert(resp == 'example value')
        
    def test_typestrict_self_and_other_args(self):
        """
        #### Function:
            - Typestrict.typestrict
        #### Inputs:
            -@func: function called using self arg, and others
        #### Expected Behaviour:
            - analyse_arguments is called
            - the argspec is > 0, and the first argument is self
            - there are no kwargs used, so the first argument is popped off the list
            - the remaining args list has values in it, so construct_kwargs and pass to check_kwargs
            - the values passed in match the typehints, so the function returns with no exception
        #### Assertions:
            - The function returns the expected values 
        """
        class ExampleClass:
            def __init__(self):
                pass
            
            @Typestrict.typestrict
            def examplefunc(self, arg1: str, arg2: int):
                return(arg1, arg2)
            
        instance = ExampleClass()
        resp1, resp2 = ExampleClass.examplefunc(instance, 'ex', 1)
        assert(resp1 == 'ex')
        assert(resp2 == 1)
        
        
    def test_typestrict_self_and_other_kwargs(self):
        """
        #### Function:
            - Typestrict.typestrict
        #### Inputs:
            -@func: function called using self kwarg, and others
        #### Expected Behaviour:
            - analyse_arguments is called
            - the argspec is > 0 and the first argument is self
            - self is in the kwarg dict, so it's deleted
            - the remaining kwargs are passed into _construct_kwargs and _check_kwargs
            - the kwargs match the typehints, so the function returns with no exception
        #### Assertions:
            - the funcion returns the expected values
        """
        class ExampleClass:
            def __init__(self):
                pass
            
            @Typestrict.typestrict
            def examplefunc(self, arg1: str, arg2: int):
                return(arg1, arg2)
            
        instance = ExampleClass()
        resp1, resp2 = ExampleClass.examplefunc(self=instance, arg1='ex', arg2=1)
        assert(resp1 == 'ex')
        assert(resp2 == 1)        
        
    
    def test_typestrict_self_and_args_and_kwargs(self):
        """
        #### Function:
            - Typestrict.typestrict
        #### Inputs:
            -@func: function called using self arg, and other kwargs and args
        #### Expected Behaviour:
            - analyse_arguments is called 
            - the argspec is > 0 and the first argument is self
            - self is in the args, so it's popped from the list 
            - the retemaining args and kwargs are passed into the _construct_kwargs and _check_kwargs
            - the incoming values and the typehints matched so it returns with no exception
        #### Assertions:
            - the functions returns the expected values, no exception
        """
        class ExampleClass:
            def __init__(self):
                pass
            
            @Typestrict.typestrict
            def examplefunc(self, arg1: str, arg2: int, arg3: list[str], arg4: str):
                return(arg1, arg2, arg3, arg4)
        
        instance = ExampleClass()
        resp1, resp2, resp3, resp4 = instance.examplefunc('ex', 1, arg3=['val'], arg4='last')
        assert(resp1 == 'ex')
        assert(resp2 == 1)
        assert(resp3 == ['val'])
        assert(resp4 == 'last')
        
    def test_typestrict_args_only(self):
        """
        #### Function:
            - Typestrict.typestrict
        #### Inputs:
            -@func: function called with only args
        #### Expected Behaviour:
            - analyse_arguments is called
            - the argspec is >0, but the first argument isn't self, so condition isn't met 
            - the next condition is met, and the args are turned into kwargs using 
                _construct_kwargs, then passed to _checK_kwargs
            - the incoming values and the typehints match, so it returns with no exception
        #### Assertions:
            - the function returns the expected values, no exception
        """
        @Typestrict.typestrict
        def examplefunc(arg1: str, arg2: int, arg3: list[str], arg4: str):
            return(arg1, arg2, arg3, arg4)
        resp1, resp2, resp3, resp4 = examplefunc('ex', 1, ['val'], 'last')
        assert(resp1 == 'ex')
        assert(resp2 == 1)
        assert(resp3 == ['val'])
        assert(resp4 == 'last')      
    
    def test_typestrict_kwargs_only(self):
        """
        #### Function:
            - Typestrict.typestrict
        #### Inputs:
            -@func: function called with only kwargs
        #### Expected Behaviour:
            - analyse_arguments is called 
            - the argspec is > 0, but the first argument isn't self, so condition isn't met
            - the next condition is met, _construct_kwargs is called, then _check_kwargs
            - the incoming types and typehints match, so no exception is thrown and function is called
        #### Assertions:
            - the function returns the excpected value, no exception
        """
        @Typestrict.typestrict
        def examplefunc(arg1: str, arg2: int, arg3: list[str], arg4: str):
            return(arg1, arg2, arg3, arg4)
        resp1, resp2, resp3, resp4 = examplefunc(arg1='ex', arg2=1, arg3=['val'], arg4='last')
        assert(resp1 == 'ex')
        assert(resp2 == 1)
        assert(resp3 == ['val'])
        assert(resp4 == 'last')      
        
    def test_typestrict_args_and_kwargs(self):
        """
        #### Function:
            - Typestrict.typestrict
        #### Inputs:
            -@func: function called with args and kwargs
        #### Expected Behaviour:
            - analyse_arguments is called 
            - the argspec is > 0, but the first argument isn't self, so condition isn't met
            - the next condition is met, _construct_kwargs is called, then _check_kwargs
            - the incoming types and typehints match, so no exception is thrown and function is called
        #### Assertions:
            - the function returns the expected values, no exceptions
        """
        @Typestrict.typestrict
        def examplefunc(arg1: str, arg2: int, arg3: list[str], arg4: str):
            return(arg1, arg2, arg3, arg4)
        resp1, resp2, resp3, resp4 = examplefunc('ex', 1, arg3=['val'], arg4='last')
        assert(resp1 == 'ex')
        assert(resp2 == 1)
        assert(resp3 == ['val'])
        assert(resp4 == 'last')      
                
    def test_typestrict_args_and_kwargs_fail(self):
        """
        #### Function:
            - Typestrict.typestrict
        #### Inputs:
            -@func: function called with args and kwargs
        #### Expected Behaviour:
            - analyse_arguments is called 
            - the argspec is > 0, but the first argument isn't self, so condition isn't met
            - the next condition is met, _construct_kwargs is called, then _check_kwargs
            - the incoming types and typehints do not match, so an exception is thrown
        #### Assertions:
            - the function throws the expected exception
        """
        @Typestrict.typestrict
        def examplefunc(arg1: str, arg2: int, arg3: list[str], arg4: str):
            return(arg1, arg2, arg3, arg4)
        with self.assertRaises(Exception) as context:
            resp1, resp2, resp3, resp4 = examplefunc('ex', 1, arg3=2, arg4='last')
        assert(str(context.exception) == 'Argument "arg3" in function "examplefunc" expected value of type "<class \'list\'>", got "<class \'int\'>"')

    def test_typestrict_defaults(self):
        """
        #### Function:
            - Typestrict.typestrict
        #### Inputs:
            -@func: function called with args and  kwargs, it also has default values
        #### Expected Behaviour:
            - analyse_arguments is called 
            - the argspec is > 0, but the first argument isn't self, so that condition isn't met 
            - the next condition is met, _construct_kwargs is called, then _check_kwargs
            - the incoing types and typehints match, so no exception is thrown
        #### Assertions:
            - the function returns the expected values (implicitly asserting it runs)
        """
        @Typestrict.typestrict
        def examplefunc(arg1: str, arg2: int, arg3: str = 'test'):
            return(arg1, arg2, arg3)
        resp1, resp2, resp3 = examplefunc('ex', arg2=1)
        assert(resp1 == 'ex')
        assert(resp2 == 1)
        assert(resp3 == 'test')