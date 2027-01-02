# React Native and Expo

Read when the change is in a React Native or Expo app. React rules: `../react.md` (section I). Store shipping: the `app-store` workflow. Motion recipes: the website skill's `craft/emil-motion`.

## House rules

- Check the Expo SDK and architecture first; install native packages with `npx expo install` so versions match.
- Long lists use `FlatList` or FlashList with stable keys and memoized rows, never `ScrollView` with `.map`.
- Server data lives in the data library; keep only real client state in a store. Do not copy one into the other.
- Animate `transform` and `opacity` on the UI thread (Reanimated). Do not set React state on every frame.
- Text sits inside `<Text>`. Respect safe areas, the keyboard and the Android back button.
- `Pressable` with a role, a label and at least a 44 by 44 point target.

## Security

- Tokens go in the Keychain or Keystore (`expo-secure-store`), never AsyncStorage.
- Everything in the bundle, including `EXPO_PUBLIC_` values, can be read by users.
- Deep links and push payloads are outside input: validate the target and require sign-in again for sensitive screens.

## Traps

- Works in Expo Go, fails in a build: a native module is missing. Use a development build.
- Works in debug, slow in release or the reverse: always measure a release build on a mid-range Android phone.
- Large images decoded at full size; listeners and timers not removed on unmount.
- Changing native config needs a new build; an over-the-air update cannot carry it.

## Checks

`npx expo-doctor`, `tsc --noEmit`, lint, tests with React Native Testing Library, then the changed flow on one iOS and one Android device or simulator. Say which was not available.
