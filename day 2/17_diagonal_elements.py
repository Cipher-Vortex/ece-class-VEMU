# Diagonal Elements

n = int(input("Enter size of square matrix (N): "))

print("Enter matrix:")
matrix = [list(map(int, input().split())) for _ in range(n)]

primary = []
secondary = []

for i in range(n):
    primary.append(matrix[i][i])
    secondary.append(matrix[i][n - 1 - i])

print("Primary Diagonal:", primary)
print("Secondary Diagonal:", secondary)



<div class="coding-question__left-pane__wrapper"><section class="question-view__title-wrapper"><h2 class="disable-text-selection question-view__title">1. Python: Multiset Implementation</h2></section><section class="question-view__instruction"><div class="candidate-rich-text disable-text-selection"><div id="6pp7f3j08q1-instruction"><p>A <em>multiset</em> is the same as a set except that an element might occur more than once in a multiset. Implement a multiset data structure in Python. Given a template for the <em>Multiset</em> class, implement 4 methods:</p>

<p>&nbsp;</p>

<ul>
	<li>
	<p><em>add(self, val)</em>: adds <em>val</em> to the multiset</p>
	</li>
	<li>
	<p><em>remove(self, val)</em>: if <em>val</em> is in the multiset, removes <em>val</em> from the multiset;&nbsp;otherwise, do nothing</p>
	</li>
	<li>
	<p>__contains__(self, val):&nbsp;returns True if <em>val</em> is in the multiset;&nbsp;otherwise, it&nbsp;returns False</p>
	</li>
	<li>
	<p>__len__(self): returns the number of elements in the multiset</p>
	</li>
</ul>

<p>&nbsp;</p>

<p>Additional methods are allowed as necessary.</p>

<p>&nbsp;</p>

<p>The implementations of the 4 required methods will be tested by a provided code stub on several input files.&nbsp;Each input file contains <i>several</i>&nbsp;operations, each of one of the below types. Values returned by <em>query</em> and <em>size</em> operations are appended to a&nbsp;<em>result</em>&nbsp;list, which is printed as the output by the provided code stub.</p>

<p>&nbsp;</p>

<ul>
	<li>add val: calls add(val) on the Multiset instance</li>
	<li>remove val: calls remove(val) on the Multiset instance</li>
	<li>query val: appends the result of expression <em>val</em> in <em>m,</em> where <em>m</em> is an instance of&nbsp;Multiset, and appends the value of that expression to the <em>result</em> list</li>
	<li>size: calls len(m), where <em>m</em> is an instance of Multiset, and appends the returned value to the <em>result</em> list</li>
</ul>

<p>&nbsp;</p>

<p>Complete the class Multiset in the editor below with the 4 methods given above (add, remove, __contains__, and __len__).</p>

<div class="ps-content-wrapper-v0">
<p>&nbsp;</p>

<p class="section-title" data-a11y="p-s-t" role="heading" aria-level="4">Constraints</p>

<ul>
	<li>
	<p>1 ≤ number of operations in one test file&nbsp;≤ 10<sup>5</sup></p>
	</li>
	<li>
	<p>if <em>val</em> is a parameter of operation, then <em>val</em>&nbsp;is an integer and 1 ≤ <em>val</em> ≤&nbsp;10<sup>9</sup></p>
	</li>
</ul>

<p>&nbsp;</p>
<!--       <StartOfInputFormat> DO NOT REMOVE THIS LINE-->

<details><summary class="section-title" data-a11y="d-s"><span data-a11y="d-s-t" role="heading" aria-level="4">Input Format Format for Custom Testing</span></summary>

<div class="collapsable-details">
<p>In the first line, there is a single integer, <em>q</em>, denoting the number of queries.</p>

<p>Then, <em>q</em> lines follow. In the <em>i<sup>th</sup></em> of them, there is a string denoting an operation and optionally an integer denoting the parameter of the operation.</p>
</div>
</details>
<!--        </StartOfInputFormat> DO NOT REMOVE THIS LINE-->

<details><summary class="section-title" data-a11y="d-s"><span data-a11y="d-s-t" role="heading" aria-level="4">Sample Case 0</span></summary>

<div class="collapsable-details">
<p class="section-title" data-a11y="d-p-s-t" role="heading" aria-level="5">Sample Input</p>

<pre>STDIN &nbsp; &nbsp; &nbsp;Function
----- &nbsp; &nbsp; &nbsp;--------
12      →  number of queries, q = 12
query 1 →  operations = ["query 1", "add 1", ..., "query 2", "size"]
add 1
query 1
remove 1
query 1
add 2
add 2
size
query 2
remove 2
query 2
size
</pre>

<p class="section-title" data-a11y="d-p-s-t" role="heading" aria-level="5">Sample Output</p>

<pre>False
True
False
2
True
True
1
</pre>

<p class="section-title" data-a11y="d-p-s-t" role="heading" aria-level="5">Explanation</p>

<p>There are 12 operations to be performed. Start with an empty multiset: <em>multiset = [].</em></p>

<ol>
	<li>
	<p>The first operation asks if 1 is in the multiset. It is not, so False is appended to the result: <em>result = [False].</em></p>
	</li>
	<li>
	<p>The second operation adds 1 to the multiset: <em>multiset = [1].</em></p>
	</li>
	<li>
	<p>The third operation asks if 1 is in the multiset. It is now, so True is appended to the result: <em>result = [False, True].</em></p>
	</li>
	<li>
	<p>The fourth operation removes 1 from the multiset: <em>multiset = [].</em></p>
	</li>
	<li>
	<p>The fifth operation asks if 1 is in the multiset. It is not, so False is appended to the result: <em>result = [False, True, False].</em></p>
	</li>
	<li>
	<p>The sixth operation adds 2 to the multiset: <em>multiset = [2].</em></p>
	</li>
	<li>
	<p>The seventh operation adds 2 to the multiset: <em>multiset = [2, 2].</em></p>
	</li>
	<li>
	<p>The next operation asks what is the size of the multiset: <em>result = [False, True, False, 2].</em></p>
	</li>
	<li>
	<p>The next operation asks if 2 is in the multiset. It is, so True is appended to the result: <em>result = [False, True, False, 2, True].</em></p>
	</li>
	<li>
	<p>The next operation removes 2 from the multiset: <em>multiset = [2]</em></p>
	</li>
	<li>
	<p>The next operation asks if 2 is in the multiset. It is, so True is appended to the result: <em>result = [False, True, False, 2, True, True].</em></p>
	</li>
	<li>
	<p>Finally, the last operation asks for the size of the multiset and the length, 1, is appended to the result. <em>result = [False, True, False, 2, True, True, 1]</em></p>
	</li>
</ol>
</div>
</details>

<details><summary class="section-title" data-a11y="d-s"><span data-a11y="d-s-t" role="heading" aria-level="4">Sample Case 1</span></summary>

<div class="collapsable-details">
<p class="section-title" data-a11y="d-p-s-t" role="heading" aria-level="5">Sample Input</p>

<pre>STDIN &nbsp; &nbsp; &nbsp;Function
----- &nbsp; &nbsp; &nbsp;--------
3      →   number of queries, q = 3
size   →   operations = ["size", "add 17", "size"]
add 17
size
</pre>

<p class="section-title" data-a11y="d-p-s-t" role="heading" aria-level="5">Sample Output</p>

<pre>0
1
</pre>

<p class="section-title" data-a11y="d-p-s-t" role="heading" aria-level="5">Explanation</p>

<p>There are 3 operations to be performed. Start with&nbsp;the empty multiset: <em>multiset = []</em>.</p>

<ol>
	<li>
	<p>The first asks what is the size of the multiset. Since the multiset is empty, 0 is appended to the result: <em>result = [0].</em></p>
	</li>
	<li>
	<p>The second operation adds 17 to the multiset: <em>multiset = [17].</em></p>
	</li>
	<li>
	<p>The third operation asks what is the size of the multiset. 1 is appended to the result: <em>result = [0, 1].</em></p>
	</li>
</ol>
</div>
</details>
</div>
<style type="text/css"><p><em>1 ≤ |source| ≤ 10^6 </em></p>.ps-content-wrapper-v0 div { margin: 0 auto; overflow: auto; } .ps-content-wrapper-v0 div.preheader { display: none; } .ps-content-wrapper-v0 p { white-space: pre-wrap; padding-left: 4px; padding-right: 4px; padding-top: 0px; padding-bottom: 2px; } .ps-content-wrapper-v0 p.section-title { font-weight: bold; padding-bottom: 0px; } .ps-content-wrapper-v0 ol.plain-list, .ps-content-wrapper-v0 ul.plain-list { list-style-type: none; padding: 4px; } .ps-content-wrapper-v0 li { white-space: normal; margin-top: 4px; margin-bottom: 4px; } .ps-content-wrapper-v0 code { color: black; } .ps-content-wrapper-v0 pre { background-color: #f4faff; border: 0; border-radius: 2px; margin: 8px; padding: 10px; } .ps-content-wrapper-v0 figure { background-color: transparent; display: table; margin-top: 8px; margin-bottom: 8px; text-align: center; margin-left: auto; margin-right: auto; } .ps-content-wrapper-v0 figcaption { text-align: center; display: table-caption; caption-side: bottom; margin-top: 4px; margin-bottom: 4px; } .ps-content-wrapper-v0 img { width: auto; max-width: 100%; height: auto; } .ps-content-wrapper-v0 details { background-color: transparent; padding-left: 4px; padding-right: 4px; padding-top: 0px; padding-bottom: 2px; } .ps-content-wrapper-v0 details summary { background-color: #39424e; color: white; font-weight: bold; margin-top: 4px; margin-bottom: 4px; padding: 8px; } .ps-content-wrapper-v0 details div.collapsable-details { margin: 0 auto; padding-left: 4px; padding-right: 4px; padding-top: 0px; padding-bottom: 2px; overflow: auto; } .ps-content-wrapper-v0 details div.collapsable-details pre { margin-left: 4px; margin-right: 4px; margin-top: 4px; margin-bottom: 4px; } .ps-content-wrapper-v0 table { border: 1px solid black; border-collapse: collapse; border-color: darkgray; margin: 0 auto; margin-top: 8px; margin-bottom: 8px; padding: 8px; width: 96%; table-layout: fixed; } .ps-content-wrapper-v0 table tbody tr th, .ps-content-wrapper-v0 table tbody tr td { font-weight: bold; white-space: nowrap; text-align: center; vertical-align: middle; border: 1px solid black; border-color: darkgray; padding: 8px; } .ps-content-wrapper-v0 table tbody tr th.description { width: 60%; } .ps-content-wrapper-v0 table tbody tr td { font-weight: normal; white-space: normal; } .ps-content-wrapper-v0 table.function-params tbody tr:first-child td.headers { border-bottom-width: 2px; } .ps-content-wrapper-v0 table.function-params tbody tr:last-child td { border-top-width: 2px; border-top-color: darkgray; } .ps-content-wrapper-v0 table.function-params tbody tr td.headers { width: 25%; font-weight: bold; text-align: center; border: 1px solid black; border-right-width: 2px; border-color: darkgray; } .ps-content-wrapper-v0 table.function-params tbody tr td.params-table-cell { width: 100%; height: 100%; padding: 0px; } .ps-content-wrapper-v0 table.function-params tbody tr td.params-table-cell table.params-table { width: 100%; height: 100%; padding: 0px; margin: 0px; border: 0; } .ps-content-wrapper-v0 table.function-params tbody tr td.params-table-cell table.params-table tbody tr td.code { white-space: normal; } .ps-content-wrapper-v0 table.function-params tbody tr td.params-table-cell table.params-table tbody tr th { border-top: 0; } .ps-content-wrapper-v0 table.function-params tbody tr td.params-table-cell table.params-table tbody tr th:first-child { border-left: 0; } .ps-content-wrapper-v0 table.function-params tbody tr td.params-table-cell table.params-table tbody tr th:last-child { border-right: 0; } .ps-content-wrapper-v0 table.function-params tbody tr td.params-table-cell table.params-table tbody tr:last-child td { border-bottom: 0; border-top-width: 1px; } .ps-content-wrapper-v0 table.function-params tbody tr td.params-table-cell table.params-table tbody tr td:first-child { border-left: 0; } .ps-content-wrapper-v0 table.function-params tbody tr td.params-table-cell table.params-table tbody tr td:last-child { border-right: 0; } .ps-content-wrapper-v0 .left { text-align: left; } .ps-content-wrapper-v0 .right { text-align: right; } .ps-content-wrapper-v0 .code { font-family: monospace; white-space: nowrap; } .ps-content-wrapper-v0 .json-object-array ol, .ps-content-wrapper-v0 .json-object-array ol ul { margin-top: 0px; padding-left: 14px; } .json-object-array li { float: left; margin-right: 30px; margin-left: 10px; } .json-object-array pre { padding: 4px; margin-left: 0px; }
</style>
</div></div></section></div>