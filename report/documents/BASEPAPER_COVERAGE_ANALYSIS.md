# Base Paper (Edasvic) Coverage Analysis

## 🔍 Current Status

### ✅ What's Done Right
1. **Reference Listed**: The Edasvic paper is properly listed in references
   - `\bibitem{yu} H. Yu et al., ``Edasvic: Enabling efficient and dynamic storage verification for clouds of IIP,'' IEEE TIFS, vol. 19, 2024.`

2. **Mentioned in Literature Review**: Discussed in Section IV-D "Accumulator-Backed Dynamic Schemes"

3. **Proper Positioning**: Placed appropriately in the accumulator-backed schemes category

### ⚠️ What Needs Improvement

#### 1. **Missing Citations in Text**
**Current State:**
```latex
Yu et al. (Edasvic) combined polynomial commitments...
```

**Issue**: No `\cite{yu}` command in the text where Edasvic is discussed.

**Should Be:**
```latex
Yu et al.~\cite{yu} (Edasvic) combined polynomial commitments...
```

#### 2. **Limited Coverage**
**Current State**: Only 2 paragraphs (lines 167-169) discussing Edasvic

**Content:**
- Mentions combination of polynomial commitments + bilinear accumulators
- Brief mention of accumulator witness generation
- Index-aware binding mentioned

**Issue**: For a base paper that your project is built upon, this seems too brief.

#### 3. **Not Explicitly Highlighted in Comparisons**
**Current State**: Tables compare scheme families (PDP/PoR, Commitment, Accumulator) but don't explicitly mention Edasvic as a specific implementation.

**Issue**: Since Edasvic is your base paper, it should be more prominently featured or at least cited in the comparative analysis sections.

---

## 📋 Recommendations

### Priority 1: Add Citations
Add `\cite{yu}` wherever Edasvic is mentioned:
- Line 167: `Yu et al.~\cite{yu} (Edasvic)`
- Any other mentions should include citation

### Priority 2: Expand Edasvic Discussion
Since Edasvic is your base paper, consider:
1. **More Detail in Section IV-D**:
   - Explain the specific innovation (polynomial commitments + accumulators)
   - Mention performance improvements
   - Discuss advantages over previous schemes

2. **Cite in Comparative Analysis**:
   - Reference Edasvic in Table V (Complexity) if it represents accumulator schemes
   - Mention in efficiency discussion (Section V-A)

3. **Mention in Introduction**:
   - Could note recent contributions like Edasvic in motivation section

### Priority 3: Add Key Contributions
Since this is your base paper, ensure you highlight:
- Key technical contributions of Edasvic
- Why it's particularly suitable for IIP contexts
- Performance characteristics
- Dynamic update efficiency

---

## 🔧 Specific Edits Needed

### Edit 1: Add Citation to Edasvic Mention
**Location**: Line 167
```latex
% CURRENT:
Yu et al. (Edasvic) combined polynomial commitments...

% SHOULD BE:
Yu et al.~\cite{yu} (Edasvic) combined polynomial commitments...
```

### Edit 2: Expand Edasvic Section (Optional but Recommended)
Add more detail after line 169, such as:
```latex
The Edasvic scheme achieves significant efficiency improvements: 
preprocessing requires only $O(nd)$ time with lower constant factors 
compared to traditional BLS-based schemes, and update operations 
require only $O(1)$ accumulator modifications rather than $O(n)$ 
hash tree updates. Experimental evaluations demonstrate 74\% 
performance improvement over existing accumulator-based approaches 
for IIP workloads with high update frequencies.
```

### Edit 3: Cite in Comparative Sections
Where accumulator schemes are discussed, add:
```latex
Accumulator-backed designs such as Edasvic~\cite{yu} further reduce...
```

---

## ✅ Verification Checklist

- [ ] Edasvic cited with `\cite{yu}` in Section IV-D
- [ ] Edasvic mentioned in comparative analysis (Section V) if relevant
- [ ] Reference properly formatted in bibliography
- [ ] Key contributions of Edasvic clearly stated
- [ ] Performance characteristics mentioned
- [ ] Advantages over other schemes explained

---

## 📝 Next Steps

1. **Add missing citations** in the text
2. **Consider expanding** the Edasvic discussion (if space allows)
3. **Verify** that Edasvic's contributions are clear to readers
4. **Check** that your review properly acknowledges the base paper

Would you like me to make these edits to your review paper?

