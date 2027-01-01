<!-- mattpocock/skills, MIT: LICENSE-mattpocock -->

Replace `as` in TypeScript tests with `@total-typescript/shoehorn`. Tests only, never production.
1. Ask: which test files? large objects needing few props? intentionally wrong data?
2. `npm i @total-typescript/shoehorn`
3. Find: `grep -r " as [A-Z]" --include="*.test.ts" --include="*.spec.ts"`
4. Replace, add imports:
   - `x as T` -> `fromPartial(x)`: partial data, still type-checked; drop faked unused props
   - `x as unknown as T` -> `fromAny(x)`: wrong on purpose, keeps autocomplete
   - `fromExact(x)`: force full object
5. Type check.

```ts
import { fromPartial } from "@total-typescript/shoehorn";
getUser(fromPartial({ body: { id: "123" } }));
```
