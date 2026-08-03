# Filter-heavy results

**Desktop:** persistent filter sidebar and result grid.  
**Bad mobile fix:** place all controls above results, pushing content far down.

**Decision:** keep search, result count, primary sort, and active-filter summary visible. Move detailed filters into a sheet with Apply, Clear, result preview/count, and state persistence. Keep shareable filters in the URL when the product supports it.

**Verification:** no filters, many active filters, long labels, back navigation, loading, and sheet focus.
