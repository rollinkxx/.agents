---
name: compose-navigation
description: "Use when wiring or debugging navigation in a Jetpack Compose app: type-safe routes, NavHost, nested graphs, bottom navigation state, deep links, back handling, state scoped to a destination, and navigation tests. Keeps route arguments out of string interpolation so renames fail at compile time."
triggers:
- navhost
- navcontroller
- navigation compose
- deep link compose
- back stack
- navigasi jetpack compose
---

# Compose Navigation

## Overview

Type-safe routes are the default on current `navigation-compose`. String routes
break silently on argument renames; serializable route classes fail at compile time.

## 1. Dependencies

```toml
# gradle/libs.versions.toml
navigation-compose = { module = "androidx.navigation:navigation-compose", version = "2.8.5" }
kotlinx-serialization = { module = "org.jetbrains.kotlinx:kotlinx-serialization-json", version = "1.7.3" }
```

The serialization plugin is required for type-safe routes:
`kotlin("plugin.serialization")`.

## 2. Routes

```kotlin
@Serializable data object Home
@Serializable data class Detail(val id: String, val tab: Int = 0)
@Serializable data object Settings

NavHost(navController = navController, startDestination = Home) {
    composable<Home> {
        HomeScreen(onOpen = { id -> navController.navigate(Detail(id)) })
    }
    composable<Detail> { entry ->
        val route: Detail = entry.toRoute()
        DetailScreen(id = route.id, tab = route.tab)
    }
}
```

Arguments are plain constructor parameters. No string interpolation, no
`navArgument`, no manual `Bundle` parsing.

## 3. Nested graphs

Group flows that share a back stack, so leaving the flow pops one entry:

```kotlin
@Serializable data object Onboarding

navigation<Onboarding>(startDestination = Welcome) {
    composable<Welcome> { WelcomeScreen(onNext = { navController.navigate(Permissions) }) }
    composable<Permissions> { PermissionsScreen(onDone = { navController.popBackStack(Onboarding, inclusive = true) }) }
}
```

Use `popUpTo<Onboarding> { inclusive = true }` when the flow must not be reachable
with Back after completion (splash, onboarding, login).

## 4. Bottom navigation

```kotlin
navController.navigate(destination) {
    popUpTo(navController.graph.findStartDestination().id) { saveState = true }
    launchSingleTop = true
    restoreState = true
}
```

Without `launchSingleTop` repeated taps stack duplicate destinations; without
`restoreState` switching tabs loses scroll position.

## 5. Back handling

- Predictable back: never intercept Back to hide a broken state; fix the graph.
- Compose: `BackHandler(enabled = hasUnsavedChanges) { confirmDiscard() }`.
- Predictive back (Android 14+): opt in with
  `android:enableOnBackInvokedCallback="true"` and test with the system gesture,
  not only the button.
- A `NavHost` inside a bottom sheet or dialog needs its own `NavController`; sharing
  the root controller corrupts the back stack.

## 6. Deep links

```kotlin
composable<Detail>(deepLinks = listOf(navDeepLink<Detail>(basePath = "https://example.com/detail")))
```

Add the intent filter in the manifest with `android:autoVerify="true"` for App Links
and verify with `adb shell am start -a android.intent.action.VIEW -d "https://example.com/detail/42"`.

## 7. State across navigation

- Destination-scoped state: `viewModel()` inside the `composable` block; it dies
  with the back stack entry.
- Surviving process death: `SavedStateHandle` in the ViewModel, not `rememberSaveable`
  for anything larger than UI state.
- Sharing state between two destinations: hoist to a parent graph-scoped ViewModel
  (`viewModel(remember { navController.getBackStackEntry<Parent>() })`), not a global
  singleton.

## 8. Testing navigation

```kotlin
@Test
fun clickingItem_navigatesToDetail() {
    val navController = TestNavHostController(ApplicationProvider.getApplicationContext()).apply {
        navigatorProvider.addNavigator(ComposeNavigator())
    }
    composeTestRule.setContent {
        NavHost(navController, startDestination = Home) {
            composable<Home> { HomeScreen(onOpen = { navController.navigate(Detail(it)) }) }
            composable<Detail> { DetailScreen(id = it.toRoute<Detail>().id) }
        }
    }
    composeTestRule.onNodeWithText("Item 42").performClick()
    assertEquals(Detail("42"), navController.currentBackStackEntry?.toRoute<Detail>())
}
```

Assert on the route object, not on a rendered string; text assertions hide
argument bugs.

## Red flags

- `navigate()` called from a `LaunchedEffect` on every recomposition: guard with
  `LaunchedEffect(Unit)` or a one-shot event channel.
- Navigation triggered in the ViewModel directly: the ViewModel should emit an
  event, the composable navigates.
- `popBackStack()` with no target returning false: the entry was never on the stack;
  check `popUpTo` configuration instead of adding retries.
