<script lang="ts">
	import '../app.css';

	import { Toaster } from '$lib/components/ui/sonner/index';

	let { children } = $props();
</script>

<Toaster richColors closeButton />

<div class="m-auto w-1/2 p-4 text-center">
	{@render children()}
</div>
