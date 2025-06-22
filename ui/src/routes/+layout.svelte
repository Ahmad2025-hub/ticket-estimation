<script lang="ts">
	import '../app.css';

	let { children } = $props();
</script>

<div class="m-auto w-1/2 p-4 text-center">
	{@render children()}
</div>
